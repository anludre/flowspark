insert into public.users (id, email, full_name, created_at)
values
    (gen_random_uuid(), 'david@example.com', 'David Copperfield', now()),
    (gen_random_uuid(), 'eva@example.com', 'Eva Green', now()),
    (gen_random_uuid(), 'frank@example.com', 'Frank Ocean', now());