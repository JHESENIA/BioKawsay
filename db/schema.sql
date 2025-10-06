CREATE TABLE measurements (
id serial primary key,
country varchar(8),
city varchar(128),
location varchar(128),
parameter varchar(32),
value double precision,
unit varchar(16),
measured_at timestamptz,
geom geometry(Point, 4326)
);