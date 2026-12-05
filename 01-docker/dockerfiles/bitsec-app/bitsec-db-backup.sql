--
-- PostgreSQL database dump
--

\restrict 0vcmK4hAQpixgMFneL4VEHbp63PnvMozNSyH0aD3hlhPTG3xNHnSLiz6I6Bqehr

-- Dumped from database version 16.16 (Debian 16.16-1.pgdg13+1)
-- Dumped by pg_dump version 16.16 (Debian 16.16-1.pgdg13+1)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: students; Type: TABLE; Schema: public; Owner: bitsec-user
--

CREATE TABLE public.students (
    id integer NOT NULL,
    name character varying(100)
);


ALTER TABLE public.students OWNER TO "bitsec-user";

--
-- Name: students_id_seq; Type: SEQUENCE; Schema: public; Owner: bitsec-user
--

CREATE SEQUENCE public.students_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.students_id_seq OWNER TO "bitsec-user";

--
-- Name: students_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: bitsec-user
--

ALTER SEQUENCE public.students_id_seq OWNED BY public.students.id;


--
-- Name: students id; Type: DEFAULT; Schema: public; Owner: bitsec-user
--

ALTER TABLE ONLY public.students ALTER COLUMN id SET DEFAULT nextval('public.students_id_seq'::regclass);


--
-- Data for Name: students; Type: TABLE DATA; Schema: public; Owner: bitsec-user
--

COPY public.students (id, name) FROM stdin;
1	Felix Chatira
\.


--
-- Name: students_id_seq; Type: SEQUENCE SET; Schema: public; Owner: bitsec-user
--

SELECT pg_catalog.setval('public.students_id_seq', 1, true);


--
-- Name: students students_pkey; Type: CONSTRAINT; Schema: public; Owner: bitsec-user
--

ALTER TABLE ONLY public.students
    ADD CONSTRAINT students_pkey PRIMARY KEY (id);


--
-- PostgreSQL database dump complete
--

\unrestrict 0vcmK4hAQpixgMFneL4VEHbp63PnvMozNSyH0aD3hlhPTG3xNHnSLiz6I6Bqehr

