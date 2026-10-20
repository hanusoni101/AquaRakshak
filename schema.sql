create table meters (
  id uuid primary key default gen_random_uuid(),
  name text not null,
  expected_daily_usage numeric check (expected_daily_usage > 0),
  unit text not null default 'kL',
  created_at timestamptz default now()
);

create table readings (
  id uuid primary key default gen_random_uuid(),
  meter_id uuid references meters(id) on delete cascade,
  previous_reading numeric not null check (previous_reading >= 0),
  current_reading numeric not null,
  consumption numeric not null check (consumption >= 0),
  recorded_at timestamptz default now(),
  check (current_reading >= previous_reading)
);

create table alerts (
  id uuid primary key default gen_random_uuid(),
  reading_id uuid references readings(id) on delete cascade,
  alert_type text not null,
  message text not null,
  status text not null default 'open' check (status in ('open','investigating','resolved')),
  created_at timestamptz default now()
);

create table contact_requests (
  id uuid primary key default gen_random_uuid(),
  full_name text not null,
  phone_number text not null,
  email text not null,
  booking_reason text not null,
  additional_message text,
  created_at timestamptz default now(),
  status text not null default 'new'
);

-- Lock the tables so only your backend (service_role key) can read/write
alter table meters enable row level security;
alter table readings enable row level security;
alter table alerts enable row level security;
alter table contact_requests enable row level security;
