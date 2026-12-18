-- Kondiedző: privát fejlődési fotók (2026-12-18). Csak a feltöltő láthatja, törölheti.
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('progress', 'progress', false, 3145728, array['image/jpeg','image/png','image/webp'])
on conflict (id) do update set public = false, file_size_limit = 3145728, allowed_mime_types = array['image/jpeg','image/png','image/webp'];
drop policy if exists progress_own_select on storage.objects;
drop policy if exists progress_own_insert on storage.objects;
drop policy if exists progress_own_delete on storage.objects;
create policy progress_own_select on storage.objects for select to authenticated using (bucket_id = 'progress' and (storage.foldername(name))[1] = auth.uid()::text);
create policy progress_own_insert on storage.objects for insert to authenticated with check (bucket_id = 'progress' and (storage.foldername(name))[1] = auth.uid()::text);
create policy progress_own_delete on storage.objects for delete to authenticated using (bucket_id = 'progress' and (storage.foldername(name))[1] = auth.uid()::text);
select id, public from storage.buckets where id = 'progress';
