create extension if not exists pgcrypto;

create table if not exists businesses (
  id uuid primary key default gen_random_uuid(),
  name text not null,
  address text,
  phone text,
  website text,
  category text,
  description text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create table if not exists business_records (
  id uuid primary key default gen_random_uuid(),
  business_id uuid not null references businesses(id) on delete cascade,
  source_type text not null default 'manual',
  source_label text,
  extracted_data jsonb not null default '{}'::jsonb,
  created_at timestamptz not null default now()
);

create table if not exists audit_suggestions (
  id uuid primary key default gen_random_uuid(),
  business_id uuid not null references businesses(id) on delete cascade,
  field_name text not null,
  current_value text,
  proposed_value text,
  reason text not null,
  status text not null default 'pending'
    check (status in ('pending','approved','rejected')),
  created_at timestamptz not null default now(),
  reviewed_at timestamptz
);

create table if not exists memory_events (
  id uuid primary key default gen_random_uuid(),
  business_id uuid references businesses(id) on delete cascade,
  event_type text not null,
  summary text not null,
  hindsight_event_id text,
  created_at timestamptz not null default now()
);

create index if not exists idx_business_records_business_id on business_records(business_id);
create index if not exists idx_audit_suggestions_business_status on audit_suggestions(business_id, status);
create index if not exists idx_memory_events_business_id on memory_events(business_id);
