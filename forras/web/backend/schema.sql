-- Kondiedző háttér: fiókok adatai, termek, gépek, kérdések, fotók
create table if not exists public.admin_emails (email text primary key);
alter table public.admin_emails enable row level security;

create or replace function public.is_admin() returns boolean
language sql stable security definer set search_path = '' as $$
  select exists (select 1 from public.admin_emails a where lower(a.email) = lower(coalesce(auth.jwt() ->> 'email', '')));
$$;
create or replace function public.is_end_user() returns boolean
language sql stable set search_path = '' as $$
  select coalesce(auth.role(), '') in ('authenticated', 'anon');
$$;

-- a felhasználó saját beállításai, naplója, saját helyei
create table if not exists public.user_state (
  user_id uuid primary key references auth.users(id) on delete cascade,
  data jsonb not null default '{}'::jsonb,
  updated_at timestamptz not null default now(),
  constraint user_state_size check (pg_column_size(data) < 1500000)
);
alter table public.user_state enable row level security;
create policy "state_select_own" on public.user_state for select to authenticated using ((select auth.uid()) = user_id);
create policy "state_insert_own" on public.user_state for insert to authenticated with check ((select auth.uid()) = user_id);
create policy "state_update_own" on public.user_state for update to authenticated using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);
create policy "state_delete_own" on public.user_state for delete to authenticated using ((select auth.uid()) = user_id);

-- termek
create table if not exists public.gyms (
  id uuid primary key default gen_random_uuid(),
  owner uuid not null default auth.uid() references auth.users(id) on delete cascade,
  name text not null check (char_length(name) between 2 and 120),
  city text not null default '' check (char_length(city) <= 120),
  website text not null default '' check (char_length(website) <= 300),
  status text not null default 'pending' check (status in ('pending', 'approved', 'rejected')),
  auto_ok boolean not null default false,
  check_note text not null default '',
  cover_url text not null default '' check (char_length(cover_url) <= 500),
  created_at timestamptz not null default now(),
  decided_at timestamptz
);
create unique index if not exists gyms_one_per_owner on public.gyms (owner);
create index if not exists gyms_status on public.gyms (status);
alter table public.gyms enable row level security;

create or replace function public.gyms_guard() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  if public.is_end_user() and not public.is_admin() then
    if tg_op = 'INSERT' then
      new.owner := auth.uid(); new.status := 'pending'; new.auto_ok := false; new.check_note := ''; new.decided_at := null;
    else
      new.owner := old.owner; new.status := old.status; new.auto_ok := old.auto_ok; new.check_note := old.check_note; new.decided_at := old.decided_at;
    end if;
  elsif tg_op = 'UPDATE' and new.status is distinct from old.status then
    new.decided_at := now();
  end if;
  return new;
end $$;
drop trigger if exists gyms_guard on public.gyms;
create trigger gyms_guard before insert or update on public.gyms for each row execute function public.gyms_guard();

create policy "gyms_select" on public.gyms for select to anon, authenticated
  using (status = 'approved' or owner = (select auth.uid()) or (select public.is_admin()));
create policy "gyms_insert" on public.gyms for insert to authenticated with check (owner = (select auth.uid()));
create policy "gyms_update" on public.gyms for update to authenticated
  using (owner = (select auth.uid()) or (select public.is_admin())) with check (owner = (select auth.uid()) or (select public.is_admin()));
create policy "gyms_delete" on public.gyms for delete to authenticated using (owner = (select auth.uid()) or (select public.is_admin()));

-- a terem nem nyilvános adatai (e-mail, kapcsolattartó)
create table if not exists public.gym_contacts (
  gym_id uuid primary key references public.gyms(id) on delete cascade,
  email text not null default '',
  contact text not null default '' check (char_length(contact) <= 120)
);
alter table public.gym_contacts enable row level security;
create or replace function public.gym_contacts_guard() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  if public.is_end_user() then new.email := coalesce(auth.jwt() ->> 'email', ''); end if;
  return new;
end $$;
drop trigger if exists gym_contacts_guard on public.gym_contacts;
create trigger gym_contacts_guard before insert or update on public.gym_contacts for each row execute function public.gym_contacts_guard();
create policy "gc_select" on public.gym_contacts for select to authenticated
  using ((select public.is_admin()) or exists (select 1 from public.gyms g where g.id = gym_id and g.owner = (select auth.uid())));
create policy "gc_insert" on public.gym_contacts for insert to authenticated
  with check (exists (select 1 from public.gyms g where g.id = gym_id and g.owner = (select auth.uid())));
create policy "gc_update" on public.gym_contacts for update to authenticated
  using (exists (select 1 from public.gyms g where g.id = gym_id and g.owner = (select auth.uid())))
  with check (exists (select 1 from public.gyms g where g.id = gym_id and g.owner = (select auth.uid())));

-- a terem gépei és eszközei
create table if not exists public.gym_equipment (
  id uuid primary key default gen_random_uuid(),
  gym_id uuid not null references public.gyms(id) on delete cascade,
  eq_type text not null check (char_length(eq_type) between 1 and 40),
  photo_url text not null default '' check (char_length(photo_url) <= 500),
  created_at timestamptz not null default now(),
  unique (gym_id, eq_type)
);
alter table public.gym_equipment enable row level security;
create policy "ge_select" on public.gym_equipment for select to anon, authenticated
  using (exists (select 1 from public.gyms g where g.id = gym_id and (g.status = 'approved' or g.owner = (select auth.uid()) or (select public.is_admin()))));
create policy "ge_insert" on public.gym_equipment for insert to authenticated
  with check ((select public.is_admin()) or exists (select 1 from public.gyms g where g.id = gym_id and g.owner = (select auth.uid()) and g.status = 'approved'));
create policy "ge_update" on public.gym_equipment for update to authenticated
  using ((select public.is_admin()) or exists (select 1 from public.gyms g where g.id = gym_id and g.owner = (select auth.uid()) and g.status = 'approved'))
  with check ((select public.is_admin()) or exists (select 1 from public.gyms g where g.id = gym_id and g.owner = (select auth.uid()) and g.status = 'approved'));
create policy "ge_delete" on public.gym_equipment for delete to authenticated
  using ((select public.is_admin()) or exists (select 1 from public.gyms g where g.id = gym_id and g.owner = (select auth.uid()) and g.status = 'approved'));

-- "nem tudom, mi ez" kérdések az üzemeltetőnek
create table if not exists public.asks (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null default auth.uid() references auth.users(id) on delete cascade,
  place text not null default '' check (char_length(place) <= 160),
  photo_url text not null default '' check (char_length(photo_url) <= 500),
  status text not null default 'open' check (status in ('open', 'answered')),
  answer_eq text not null default '' check (char_length(answer_eq) <= 40),
  created_at timestamptz not null default now()
);
create index if not exists asks_user on public.asks (user_id);
alter table public.asks enable row level security;
create or replace function public.asks_guard() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  if public.is_end_user() and not public.is_admin() then
    if tg_op = 'INSERT' then new.user_id := auth.uid(); new.status := 'open'; new.answer_eq := '';
    else new.user_id := old.user_id; new.status := old.status; new.answer_eq := old.answer_eq; end if;
  end if;
  return new;
end $$;
drop trigger if exists asks_guard on public.asks;
create trigger asks_guard before insert or update on public.asks for each row execute function public.asks_guard();
create policy "asks_select" on public.asks for select to authenticated using (user_id = (select auth.uid()) or (select public.is_admin()));
create policy "asks_insert" on public.asks for insert to authenticated with check (user_id = (select auth.uid()));
create policy "asks_update" on public.asks for update to authenticated using ((select public.is_admin())) with check ((select public.is_admin()));
create policy "asks_delete" on public.asks for delete to authenticated using (user_id = (select auth.uid()) or (select public.is_admin()));

revoke execute on function public.gyms_guard() from public, anon, authenticated;
revoke execute on function public.gym_contacts_guard() from public, anon, authenticated;
revoke execute on function public.asks_guard() from public, anon, authenticated;

-- fotók: nyilvánosan olvasható, mindenki csak a saját mappájába tölthet
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('photos', 'photos', true, 2097152, array['image/jpeg', 'image/png', 'image/webp'])
on conflict (id) do nothing;
create policy "photos_insert_own" on storage.objects for insert to authenticated
  with check (bucket_id = 'photos' and (storage.foldername(name))[1] = (select auth.uid())::text);
create policy "photos_update_own" on storage.objects for update to authenticated
  using (bucket_id = 'photos' and (storage.foldername(name))[1] = (select auth.uid())::text);
create policy "photos_delete_own" on storage.objects for delete to authenticated
  using (bucket_id = 'photos' and (storage.foldername(name))[1] = (select auth.uid())::text);
