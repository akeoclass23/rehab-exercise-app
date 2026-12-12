grant select on public.exercises to authenticated;
grant select, insert, update, delete on public.patients, public.patient_exercises, public.sessions, public.session_events, public.skip_reasons, public.body_checks to authenticated;
grant usage, select on all sequences in schema public to authenticated;
