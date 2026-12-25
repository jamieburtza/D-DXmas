create table if not exists public.oath_game(id int primary key default 1 check(id=1),v bigint not null default 1,doc jsonb not null default '{}',pub jsonb not null default '{}',dm_key text,setup_hash text);
create table if not exists public.oath_members(id int primary key,name text not null unique,role text not null check(role in('dm','player')),pass_hash text,chips int not null default 5 check(chips between 0 and 5),notes text not null default '',whisper text not null default '',fails int not null default 0,locked_until timestamptz);
create table if not exists public.oath_sessions(token_hash text primary key,member int not null references public.oath_members(id) on delete cascade,expires timestamptz not null);
create table if not exists public.oath_log(id bigint generated always as identity primary key,at timestamptz not null default now(),line text not null);
alter table public.oath_game enable row level security;alter table public.oath_members enable row level security;alter table public.oath_sessions enable row level security;alter table public.oath_log enable row level security;
revoke all on public.oath_game,public.oath_members,public.oath_sessions,public.oath_log from public,anon,authenticated;
insert into public.oath_members(id,name,role) values(0,'Navi','player'),(1,'Georgie','player'),(2,'Holly','dm'),(3,'Jamie','player') on conflict do nothing;
insert into public.oath_game(id) values(1) on conflict do nothing;
alter table public.oath_members add column if not exists gold int not null default 10 check(gold between 0 and 99),add column if not exists items jsonb not null default '{}';
create or replace function public.oath(a text,t text default null,p jsonb default '{}') returns jsonb language plpgsql security definer set search_path='' as $f$
declare m public.oath_members;g public.oath_game;k text;i int;n int;w text;
begin
 if a='status' then return jsonb_build_object('ready',(select pass_hash is not null from public.oath_members where id=3));end if;
 if a='login' then
  select * into m from public.oath_members where lower(name)=lower(trim(coalesce(p->>'name',''))) for update;
  if m.id is null then perform pg_sleep(0.5);return '{"error":"Choose a character."}';end if;
  k:=encode(extensions.gen_random_bytes(24),'hex');
  update public.oath_members set fails=0,locked_until=null where id=m.id;
  delete from public.oath_sessions where expires<now();
  insert into public.oath_sessions values(encode(extensions.digest(k,'sha256'),'hex'),m.id,now()+interval '7 days');
  return jsonb_build_object('token',k,'role',m.role);
 end if;
 select x.* into m from public.oath_sessions s join public.oath_members x on x.id=s.member where s.token_hash=encode(extensions.digest(coalesce(t,''),'sha256'),'hex') and s.expires>now();
 if m.id is null then return '{"error":"signin"}';end if;
 if a='logout' then delete from public.oath_sessions where token_hash=encode(extensions.digest(t,'sha256'),'hex');return '{"ok":true}';end if;
 if a='chip' then
  i:=case when m.role='dm' then coalesce((p->>'i')::int,3) else m.id end;n:=greatest(-1,least(1,(p->>'n')::int));
  update public.oath_members set chips=greatest(0,least(5,chips+n)) where id=i returning name,chips into w,n;
  insert into public.oath_log(line) values(m.name||' set '||case when w=m.name then 'their own' else w||'''s' end||' chips to '||n);
  update public.oath_game set v=v+1 where id=1;
 elsif a='buy' then
  i:=case when m.role='dm' then coalesce((p->>'i')::int,3) else m.id end;w:=p->>'item';k:=null;
  n:=('{"potion":4,"coin":3,"scroll":5,"might":8,"cunning":8,"magic":8,"heart":8,"crown":6,"dragon":9,"wings":12}'::jsonb->>w)::int;
  if n is null then return '{"error":"That isn''t for sale."}';end if;
  update public.oath_members set gold=gold-n,items=jsonb_set(items,array[w],to_jsonb(coalesce((items->>w)::int,0)+1)) where id=i and gold>=n and (w in('potion','coin','scroll') or coalesce((items->>w)::int,0)=0) returning name into k;
  if k is null then return '{"error":"Not enough gold, or it is already owned."}';end if;
  insert into public.oath_log(line) values(k||' bought: '||w);update public.oath_game set v=v+1 where id=1;
 elsif a='use' then
  i:=case when m.role='dm' then coalesce((p->>'i')::int,3) else m.id end;w:=p->>'item';k:=null;
  if w is null or w not in('potion','coin','scroll') then return '{"error":"That can''t be used up."}';end if;
  update public.oath_members set items=jsonb_set(items,array[w],to_jsonb((items->>w)::int-1)),chips=case when w='potion' then least(5,chips+2) else chips end where id=i and coalesce((items->>w)::int,0)>0 returning name into k;
  if k is null then return '{"error":"There are none left."}';end if;
  insert into public.oath_log(line) values(k||' used: '||w);update public.oath_game set v=v+1 where id=1;
 elsif a='notes' then update public.oath_members set notes=left(coalesce(p->>'text',''),8000) where id=m.id;return '{"ok":true}';
 elsif a<>'get' then
  if m.role<>'dm' then return '{"error":"Only the Dungeon Master can do that."}';end if;
  if a='key' then return (select jsonb_build_object('key',dm_key) from public.oath_game where id=1);
  elsif a='save' then
   if length((p->'doc')::text)>200000 or length((p->'pub')::text)>60000 then return '{"error":"Too big."}';end if;
   for i in 0..3 loop n:=coalesce((p->'dc'->>i)::int,0);if n<>0 then update public.oath_members set chips=greatest(0,least(5,chips+n)) where id=i;end if;end loop;
   update public.oath_game set doc=coalesce(p->'doc',doc),pub=coalesce(p->'pub',pub),v=v+1 where id=1;
  elsif a='gold' then update public.oath_members set gold=greatest(0,least(99,gold+(p->>'n')::int)) where p->>'i' is null or id=(p->>'i')::int;update public.oath_game set v=v+1 where id=1;
  elsif a='newgame' then update public.oath_members set gold=10,items='{}' where true;update public.oath_game set v=v+1 where id=1;
  elsif a='whisper' then update public.oath_members set whisper=left(coalesce(p->>'text',''),1000) where id=(p->>'i')::int;update public.oath_game set v=v+1 where id=1;
  else return '{"error":"Unknown action."}';end if;
 end if;
 select * into g from public.oath_game where id=1;
 if a='get' and (p->>'v')::bigint=g.v then return jsonb_build_object('v',g.v,'same',true);end if;
 return jsonb_build_object('v',g.v,'pub',g.pub,'c',(select jsonb_agg(chips order by id) from public.oath_members),'g',(select jsonb_agg(jsonb_build_object('gold',gold,'items',items) order by id) from public.oath_members),'me',jsonb_build_object('id',m.id,'name',m.name,'role',m.role,'notes',(select notes from public.oath_members where id=m.id),'whisper',(select whisper from public.oath_members where id=m.id)))
  ||case when m.role='dm' then jsonb_build_object('doc',g.doc,'members',(select jsonb_agg(jsonb_build_object('id',id,'name',name,'set',pass_hash is not null,'whisper',whisper) order by id) from public.oath_members),'log',(select coalesce(jsonb_agg(line),'[]') from (select line from public.oath_log order by id desc limit 8) z)) else '{}'::jsonb end;
end$f$;
revoke all on function public.oath(text,text,jsonb) from public;
grant execute on function public.oath(text,text,jsonb) to anon;
