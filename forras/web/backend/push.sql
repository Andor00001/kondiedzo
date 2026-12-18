-- Kondiedző: edzésnapi emlékeztetők (2026-12-18)
create table if not exists public.push_subs (
  id bigint generated always as identity primary key,
  user_id uuid not null references auth.users(id) on delete cascade default auth.uid(),
  endpoint text not null unique,
  p256dh text not null,
  auth text not null,
  days int[] not null default '{1,3,5}',
  hour int not null default 10 check (hour between 5 and 22),
  enabled boolean not null default true,
  last_sent date,
  created_at timestamptz not null default now()
);
alter table public.push_subs enable row level security;
drop policy if exists push_own_sel on public.push_subs;
drop policy if exists push_own_ins on public.push_subs;
drop policy if exists push_own_upd on public.push_subs;
drop policy if exists push_own_del on public.push_subs;
create policy push_own_sel on public.push_subs for select to authenticated using (user_id = auth.uid());
create policy push_own_ins on public.push_subs for insert to authenticated with check (user_id = auth.uid());
create policy push_own_upd on public.push_subs for update to authenticated using (user_id = auth.uid()) with check (user_id = auth.uid());
create policy push_own_del on public.push_subs for delete to authenticated using (user_id = auth.uid());

-- belső beállítások: csak a háttér látja (nincs szabály, így senki más nem olvashatja)
create table if not exists public.app_secrets (k text primary key, v text not null);
alter table public.app_secrets enable row level security;
revoke all on public.app_secrets from anon, authenticated;
insert into public.app_secrets (k, v) values ('cron', replace(gen_random_uuid()::text, '-', '') || replace(gen_random_uuid()::text, '-', '')) on conflict do nothing;

create extension if not exists pg_cron;
create extension if not exists pg_net;
select cron.unschedule('kondiedzo-emlekezteto') where exists (select 1 from cron.job where jobname = 'kondiedzo-emlekezteto');
select cron.schedule('kondiedzo-emlekezteto', '2 * * * *', $$
  select net.http_post(
    url := 'https://ieoeslxcnbhwavezfufa.supabase.co/functions/v1/push-reminders',
    headers := jsonb_build_object('Content-Type', 'application/json', 'x-cron', (select v from public.app_secrets where k = 'cron')),
    body := '{"run":true}'::jsonb, timeout_milliseconds := 20000);
$$);
