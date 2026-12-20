-- Kondiedző: előfizetés, próbaidő, kuponok (2026-12-20)
-- Újra futtatható. A fizetést a Stripe intézi; ide csak az állapot kerül.

-- kuponok: gym_key üres = mindenhol érvényes; 'oxy' vagy 'g:<terem-azonosító>' = csak abban a teremben
create table if not exists public.coupons (
  code text primary key check (code ~ '^[A-Z0-9][A-Z0-9-]{3,31}$'),
  gym_key text check (gym_key is null or char_length(gym_key) between 1 and 60),
  days int check (days is null or days between 1 and 3660),
  valid_until date,
  max_uses int check (max_uses is null or max_uses > 0),
  used int not null default 0,
  active boolean not null default true,
  note text not null default '' check (char_length(note) <= 200),
  created_by uuid default auth.uid(),
  created_at timestamptz not null default now()
);
alter table public.coupons enable row level security;
revoke all on public.coupons from anon;
drop policy if exists coupons_admin_all on public.coupons;
drop policy if exists coupons_owner_sel on public.coupons;
create policy coupons_admin_all on public.coupons for all to authenticated using ((select public.is_admin())) with check ((select public.is_admin()));
create policy coupons_owner_sel on public.coupons for select to authenticated
  using (gym_key in (select 'g:' || g.id::text from public.gyms g where g.owner = (select auth.uid())));

-- ki melyik kupont váltotta be
create table if not exists public.coupon_uses (
  user_id uuid not null references auth.users(id) on delete cascade,
  code text not null references public.coupons(code) on update cascade on delete cascade,
  redeemed_at timestamptz not null default now(),
  expires_at timestamptz,
  primary key (user_id, code)
);
alter table public.coupon_uses enable row level security;
revoke all on public.coupon_uses from anon;
revoke insert, update, delete on public.coupon_uses from authenticated;
drop policy if exists coupon_uses_sel on public.coupon_uses;
create policy coupon_uses_sel on public.coupon_uses for select to authenticated using (user_id = (select auth.uid()) or (select public.is_admin()));

-- próbálkozások számlálója (találgatás ellen); csak a háttér látja
create table if not exists public.coupon_tries (user_id uuid not null, at timestamptz not null default now());
create index if not exists coupon_tries_user_at on public.coupon_tries (user_id, at);
alter table public.coupon_tries enable row level security;
revoke all on public.coupon_tries from anon, authenticated;

-- előfizetések: a Stripe visszaigazolása írja, a felhasználó csak a sajátját látja
create table if not exists public.subscriptions (
  stripe_sub text primary key,
  user_id uuid references auth.users(id) on delete set null,
  customer text not null default '',
  email text not null default '',
  plan text not null default '',
  status text not null default 'incomplete',
  period_end timestamptz,
  cancel_at_period_end boolean not null default false,
  ev_at bigint not null default 0,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
create index if not exists subscriptions_user on public.subscriptions (user_id);
create index if not exists subscriptions_email on public.subscriptions (email) where user_id is null;
alter table public.subscriptions enable row level security;
revoke all on public.subscriptions from anon;
revoke insert, update, delete on public.subscriptions from authenticated;
drop policy if exists subscriptions_sel on public.subscriptions;
create policy subscriptions_sel on public.subscriptions for select to authenticated using (user_id = (select auth.uid()) or (select public.is_admin()));

-- a próbaidő kezdete fiókonként (újratelepítés nem indítja újra)
create table if not exists public.access_start (
  user_id uuid primary key references auth.users(id) on delete cascade,
  t0 timestamptz not null default now()
);
alter table public.access_start enable row level security;
revoke all on public.access_start from anon, authenticated;

-- kupon beváltása
create or replace function public.redeem_coupon(p_code text) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  v_uid uuid := auth.uid();
  v_code text := upper(regexp_replace(coalesce(p_code, ''), '\s', '', 'g'));
  c public.coupons%rowtype;
  v_exp timestamptz;
  v_n int;
begin
  if v_uid is null then return jsonb_build_object('ok', false, 'err', 'auth'); end if;
  select count(*) into v_n from public.coupon_tries t where t.user_id = v_uid and t.at > now() - interval '1 hour';
  if v_n >= 10 then return jsonb_build_object('ok', false, 'err', 'rate'); end if;
  insert into public.coupon_tries (user_id) values (v_uid);
  select * into c from public.coupons where code = v_code for update;
  if not found or not c.active then return jsonb_build_object('ok', false, 'err', 'nocode'); end if;
  if c.valid_until is not null and c.valid_until < current_date then return jsonb_build_object('ok', false, 'err', 'expired'); end if;
  if exists (select 1 from public.coupon_uses u where u.user_id = v_uid and u.code = v_code) then
    delete from public.coupon_tries where user_id = v_uid;
    return jsonb_build_object('ok', true, 'again', true, 'gym_key', c.gym_key);
  end if;
  if c.max_uses is not null and c.used >= c.max_uses then return jsonb_build_object('ok', false, 'err', 'full'); end if;
  v_exp := case when c.days is not null then now() + make_interval(days => c.days) end;
  insert into public.coupon_uses (user_id, code, expires_at) values (v_uid, v_code, v_exp);
  update public.coupons set used = used + 1 where code = v_code;
  delete from public.coupon_tries where user_id = v_uid;
  return jsonb_build_object('ok', true, 'gym_key', c.gym_key, 'expires_at', v_exp, 'days', c.days);
end $$;
revoke all on function public.redeem_coupon(text) from public, anon;
grant execute on function public.redeem_coupon(text) to authenticated;

-- mihez van hozzáférésem: próbaidő kezdete, előfizetés, élő kuponok
create or replace function public.my_access(p_t0 timestamptz default null) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare
  v_uid uuid := auth.uid();
  v_mail text := lower(coalesce(auth.jwt() ->> 'email', ''));
  v_t0 timestamptz;
  v_sub jsonb;
  v_c jsonb;
begin
  if v_uid is null then return jsonb_build_object('auth', false); end if;
  insert into public.access_start (user_id, t0) values (v_uid, least(now(), coalesce(p_t0, now()))) on conflict (user_id) do nothing;
  select a.t0 into v_t0 from public.access_start a where a.user_id = v_uid;
  if v_mail <> '' then
    update public.subscriptions set user_id = v_uid where user_id is null and email = v_mail;
  end if;
  select jsonb_build_object('plan', s.plan, 'status', s.status, 'period_end', s.period_end, 'cancel', s.cancel_at_period_end,
      'active', (s.status in ('active', 'trialing', 'past_due') and (s.period_end is null or s.period_end > now() - interval '2 days')))
    into v_sub from public.subscriptions s where s.user_id = v_uid
    order by (s.status in ('active', 'trialing', 'past_due')) desc, s.period_end desc nulls last limit 1;
  select coalesce(jsonb_agg(jsonb_build_object('code', u.code, 'gym_key', c.gym_key,
      'expires_at', least(u.expires_at, (c.valid_until + 1)::timestamptz)) order by u.redeemed_at), '[]'::jsonb)
    into v_c from public.coupon_uses u join public.coupons c on c.code = u.code
    where u.user_id = v_uid and c.active and (u.expires_at is null or u.expires_at > now()) and (c.valid_until is null or c.valid_until >= current_date);
  return jsonb_build_object('auth', true, 't0', v_t0, 'sub', v_sub, 'coupons', v_c, 'now', now());
end $$;
revoke all on function public.my_access(timestamptz) from public, anon;
grant execute on function public.my_access(timestamptz) to authenticated;

-- a Stripe visszaigazolása ezen keresztül ír (csak a háttérfüggvény hívhatja)
create or replace function public.sub_upsert(p jsonb) returns void
language plpgsql security definer set search_path = '' as $$
declare
  v_uid uuid;
  v_email text := lower(coalesce(p ->> 'email', ''));
  v_ev bigint := coalesce((p ->> 'ev')::bigint, 0);
begin
  if coalesce(p ->> 'stripe_sub', '') = '' then return; end if;
  begin v_uid := (p ->> 'user_id')::uuid; exception when others then v_uid := null; end;
  if v_uid is not null and not exists (select 1 from auth.users u where u.id = v_uid) then v_uid := null; end if;
  if v_uid is null and v_email <> '' then select u.id into v_uid from auth.users u where lower(u.email) = v_email limit 1; end if;
  insert into public.subscriptions as s (stripe_sub, user_id, customer, email, plan, status, period_end, cancel_at_period_end, ev_at)
  values (p ->> 'stripe_sub', v_uid, coalesce(p ->> 'customer', ''), v_email, coalesce(p ->> 'plan', ''),
          coalesce(p ->> 'status', 'incomplete'), (p ->> 'period_end')::timestamptz, coalesce((p ->> 'cancel')::boolean, false), v_ev)
  on conflict (stripe_sub) do update set
    user_id = coalesce(s.user_id, excluded.user_id),
    customer = case when excluded.customer <> '' then excluded.customer else s.customer end,
    email = case when excluded.email <> '' then excluded.email else s.email end,
    plan = case when excluded.plan <> '' and v_ev >= s.ev_at then excluded.plan else s.plan end,
    status = case when p ? 'status' and v_ev >= s.ev_at then excluded.status else s.status end,
    period_end = case when p ? 'period_end' and v_ev >= s.ev_at then coalesce(excluded.period_end, s.period_end) else s.period_end end,
    cancel_at_period_end = case when p ? 'cancel' and v_ev >= s.ev_at then excluded.cancel_at_period_end else s.cancel_at_period_end end,
    ev_at = greatest(s.ev_at, v_ev),
    updated_at = now();
end $$;
revoke all on function public.sub_upsert(jsonb) from public, anon, authenticated;
grant execute on function public.sub_upsert(jsonb) to service_role;

select 'kesz' as allapot,
  (select count(*) from information_schema.tables where table_schema = 'public' and table_name in ('coupons', 'coupon_uses', 'coupon_tries', 'subscriptions', 'access_start')) as tablak,
  (select count(*) from pg_proc p join pg_namespace n on n.oid = p.pronamespace where n.nspname = 'public' and p.proname in ('redeem_coupon', 'my_access', 'sub_upsert')) as fuggvenyek;
