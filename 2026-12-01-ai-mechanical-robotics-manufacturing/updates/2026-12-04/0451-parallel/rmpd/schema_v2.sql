--
-- PostgreSQL database dump
--

\restrict 2VVHaAkxeOTFj3RznLQbXimkJvHgtrWySkKlQbaqRv4yowg2HyI22D22WMRQ3Vz

-- Dumped from database version 16.11 (Ubuntu 16.11-1.pgdg22.04+1)
-- Dumped by pg_dump version 16.13 (Ubuntu 16.13-1.pgdg22.04+1)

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

--
-- Name: evaluation; Type: SCHEMA; Schema: -; Owner: -
--

CREATE SCHEMA evaluation;


--
-- Name: motion; Type: SCHEMA; Schema: -; Owner: -
--

CREATE SCHEMA motion;

-- pgvector (vector type of motion.traj_embeddings) lives in schema motion
CREATE EXTENSION IF NOT EXISTS vector SCHEMA motion;


--
-- Name: prognosis; Type: SCHEMA; Schema: -; Owner: -
--

CREATE SCHEMA prognosis;


--
-- Name: simulation; Type: SCHEMA; Schema: -; Owner: -
--

CREATE SCHEMA simulation;


SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: acc_position; Type: TABLE; Schema: evaluation; Owner: -
--

CREATE TABLE evaluation.acc_position (
    segment_id text NOT NULL,
    traj_id text NOT NULL,
    stop_point real,
    pos_mode text NOT NULL,
    dx double precision,
    dy double precision,
    dz double precision,
    p double precision,
    q_deg double precision,
    n_rest integer,
    t_rest_ms double precision,
    v_min_mm_s double precision,
    p1_sidtw double precision,
    definition text DEFAULT 'v2: window 0.2 s; rest = >= 5 samples < 5 mm/s, else nearest'::text NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    rx_deg double precision,
    ry_deg double precision,
    rz_deg double precision
);


--
-- Name: ed_evaluation; Type: TABLE; Schema: evaluation; Owner: -
--

CREATE TABLE evaluation.ed_evaluation (
    traj_id character varying,
    seg_id character varying,
    ed_deviation numeric,
    points_order numeric,
    ed_cmd_x numeric,
    ed_cmd_y numeric,
    ed_cmd_z numeric,
    ed_act_x numeric,
    ed_act_y numeric,
    ed_act_z numeric
);


--
-- Name: ed_info; Type: TABLE; Schema: evaluation; Owner: -
--

CREATE TABLE evaluation.ed_info (
    traj_id character varying,
    seg_id character varying,
    ed_min_distance numeric,
    ed_max_distance numeric,
    ed_average_distance numeric,
    ed_standard_deviation numeric
);


--
-- Name: gd_evaluation; Type: TABLE; Schema: evaluation; Owner: -
--

CREATE TABLE evaluation.gd_evaluation (
    traj_id character varying,
    seg_id character varying,
    gd_deviation numeric,
    gd_cmd_x numeric,
    gd_cmd_y numeric,
    gd_cmd_z numeric,
    gd_cmd_w numeric,
    gd_act_x numeric,
    gd_act_y numeric,
    gd_act_z numeric,
    gd_act_w numeric,
    points_order numeric
);


--
-- Name: gd_info; Type: TABLE; Schema: evaluation; Owner: -
--

CREATE TABLE evaluation.gd_info (
    traj_id character varying,
    seg_id character varying NOT NULL,
    gd_min_distance numeric,
    gd_max_distance numeric,
    gd_average_distance numeric,
    gd_standard_deviation numeric
);


--
-- Name: qdtw_evaluation; Type: TABLE; Schema: evaluation; Owner: -
--

CREATE TABLE evaluation.qdtw_evaluation (
    traj_id character varying,
    seg_id character varying,
    qdtw_deviation numeric,
    qdtw_cmd_x numeric,
    qdtw_cmd_y numeric,
    qdtw_cmd_z numeric,
    qdtw_cmd_w numeric,
    qdtw_act_x numeric,
    qdtw_act_y numeric,
    qdtw_act_z numeric,
    qdtw_act_w numeric,
    points_order numeric
);


--
-- Name: qdtw_info; Type: TABLE; Schema: evaluation; Owner: -
--

CREATE TABLE evaluation.qdtw_info (
    traj_id character varying,
    seg_id character varying NOT NULL,
    qdtw_min_distance numeric,
    qdtw_max_distance numeric,
    qdtw_average_distance numeric,
    qdtw_standard_deviation numeric
);


--
-- Name: sidtw_evaluation; Type: TABLE; Schema: evaluation; Owner: -
--

CREATE TABLE evaluation.sidtw_evaluation (
    traj_id character varying,
    seg_id character varying,
    sidtw_deviation numeric,
    sidtw_cmd_x numeric,
    sidtw_cmd_y numeric,
    sidtw_cmd_z numeric,
    sidtw_act_x numeric,
    sidtw_act_y numeric,
    sidtw_act_z numeric,
    points_order numeric
);


--
-- Name: sidtw_info; Type: TABLE; Schema: evaluation; Owner: -
--

CREATE TABLE evaluation.sidtw_info (
    traj_id character varying,
    seg_id character varying,
    sidtw_min_distance numeric,
    sidtw_max_distance numeric,
    sidtw_average_distance numeric,
    sidtw_standard_deviation numeric
);


--
-- Name: calibration_info; Type: TABLE; Schema: motion; Owner: -
--

CREATE TABLE motion.calibration_info (
    calibration_date character varying(12) NOT NULL,
    offset_matrix double precision[],
    robot_to_instrument double precision[],
    robot_model character varying DEFAULT 'abb_irb4400'::character varying NOT NULL
);


--
-- Name: robot_info; Type: TABLE; Schema: motion; Owner: -
--

CREATE TABLE motion.robot_info (
    robot_model character varying NOT NULL,
    location character varying,
    model_year integer,
    max_payload double precision,
    vel_max double precision,
    accel_max double precision,
    firmware character varying,
    description character varying,
    axes integer,
    reach_xy double precision,
    reach_z_max double precision,
    reach_z_min double precision,
    ws_x_min double precision,
    ws_x_max double precision,
    ws_y_min double precision,
    ws_y_max double precision,
    ws_z_min double precision,
    ws_z_max double precision
);


--
-- Name: tag_info; Type: TABLE; Schema: motion; Owner: -
--

CREATE TABLE motion.tag_info (
    tag character varying NOT NULL,
    robot character varying NOT NULL,
    type character varying,
    plane character varying,
    reorientation_xy character varying,
    reorientation_z character varying,
    min_distance character varying,
    ws_x_max numeric,
    ws_y_max numeric,
    ws_z_max numeric,
    ws_x_min numeric,
    ws_y_min numeric,
    ws_z_min numeric,
    vel_max numeric,
    vel_min numeric,
    stop_point numeric,
    map boolean,
    map_th numeric,
    kdtree boolean,
    kdtree_th numeric,
    comment text
);


--
-- Name: temperature_info; Type: TABLE; Schema: motion; Owner: -
--

CREATE TABLE motion.temperature_info (
    date timestamp without time zone,
    temperature_air double precision
);


--
-- Name: traj_accel_act; Type: TABLE; Schema: motion; Owner: -
--

CREATE TABLE motion.traj_accel_act (
    traj_id character varying(50),
    seg_id character varying(50),
    "timestamp" character varying(50),
    tcp_accel_act double precision
);


--
-- Name: traj_accel_cmd; Type: TABLE; Schema: motion; Owner: -
--

CREATE TABLE motion.traj_accel_cmd (
    traj_id character varying,
    seg_id character varying,
    "timestamp" character varying,
    tcp_accel_cmd double precision
);


--
-- Name: traj_embeddings; Type: TABLE; Schema: motion; Owner: -
--

CREATE TABLE motion.traj_embeddings (
    seg_id character varying NOT NULL,
    traj_id character varying,
    joint_embedding motion.vector(60),
    position_embedding motion.vector(30),
    orientation_embedding motion.vector(30),
    velocity_embedding motion.vector(30),
    metadata_embedding motion.vector(10)
);


--
-- Name: traj_info; Type: TABLE; Schema: motion; Owner: -
--

CREATE TABLE motion.traj_info (
    traj_id character varying(50) NOT NULL,
    robot_model character varying(50),
    path_planning character varying(50),
    recording_date character varying(50),
    start_time character varying(50),
    end_time character varying(50),
    source_data_act character varying(50),
    source_data_cmd character varying(50),
    record_filename character varying(100),
    number_setpoints integer,
    freq_pose_act double precision,
    freq_position_cmd double precision,
    freq_orientation_cmd double precision,
    freq_vel_act double precision,
    freq_vel_cmd double precision,
    freq_accel_act double precision,
    freq_joint_states double precision,
    number_pose_act integer,
    number_vel_act integer,
    number_accel_act integer,
    number_position_cmd integer,
    number_orientation_cmd integer,
    number_vel_cmd integer,
    number_joint_states integer,
    weight double precision,
    transformation_matrix character varying,
    number_accel_cmd integer,
    freq_accel_cmd double precision,
    tag character varying,
    x_start double precision,
    y_start double precision,
    z_start double precision,
    qx_start double precision,
    qy_start double precision,
    qz_start double precision,
    qw_start double precision
);


--
-- Name: traj_joint_states; Type: TABLE; Schema: motion; Owner: -
--

CREATE TABLE motion.traj_joint_states (
    traj_id character varying(50),
    seg_id character varying(50),
    "timestamp" character varying(50),
    joint_1 double precision,
    joint_2 double precision,
    joint_3 double precision,
    joint_4 double precision,
    joint_5 double precision,
    joint_6 double precision
);


--
-- Name: traj_metadata; Type: TABLE; Schema: motion; Owner: -
--

CREATE TABLE motion.traj_metadata (
    seg_id character varying(50) NOT NULL,
    traj_id character varying(50) NOT NULL,
    movement_type character varying(20),
    duration double precision,
    weight double precision,
    length double precision,
    min_vel double precision,
    max_vel double precision,
    mean_vel double precision,
    median_vel double precision,
    std_vel double precision,
    min_accel double precision,
    max_accel double precision,
    mean_accel double precision,
    median_accel double precision,
    std_accel double precision,
    position_x double precision,
    position_y double precision,
    position_z double precision
);


--
-- Name: traj_orientation_cmd; Type: TABLE; Schema: motion; Owner: -
--

CREATE TABLE motion.traj_orientation_cmd (
    traj_id character varying(50),
    seg_id character varying(50),
    "timestamp" character varying(50),
    qx_cmd double precision,
    qy_cmd double precision,
    qz_cmd double precision,
    qw_cmd double precision
);


--
-- Name: traj_pose_act; Type: TABLE; Schema: motion; Owner: -
--

CREATE TABLE motion.traj_pose_act (
    traj_id character varying,
    seg_id character varying,
    "timestamp" character varying,
    x_act numeric,
    y_act numeric,
    z_act numeric,
    qx_act double precision,
    qy_act double precision,
    qz_act double precision,
    qw_act double precision
);


--
-- Name: traj_pose_act_raw; Type: TABLE; Schema: motion; Owner: -
--

CREATE TABLE motion.traj_pose_act_raw (
    traj_id character varying(50),
    seg_id character varying(50),
    "timestamp" character varying(50),
    x_act_raw double precision,
    y_act_raw double precision,
    z_act_raw double precision,
    qx_act_raw double precision,
    qy_act_raw double precision,
    qz_act_raw double precision,
    qw_act_raw double precision
);


--
-- Name: traj_position_cmd; Type: TABLE; Schema: motion; Owner: -
--

CREATE TABLE motion.traj_position_cmd (
    traj_id character varying(50),
    seg_id character varying(50),
    "timestamp" character varying(50),
    x_cmd double precision,
    y_cmd double precision,
    z_cmd double precision
);


--
-- Name: traj_setpoints; Type: TABLE; Schema: motion; Owner: -
--

CREATE TABLE motion.traj_setpoints (
    traj_id character varying(50),
    seg_id character varying(50),
    "timestamp" character varying(50),
    x_reached double precision,
    y_reached double precision,
    z_reached double precision,
    qx_reached double precision,
    qy_reached double precision,
    qz_reached double precision,
    qw_reached double precision,
    x_support double precision,
    y_support double precision,
    z_support double precision,
    qx_support double precision,
    qy_support double precision,
    qz_support double precision,
    qw_support double precision,
    vel_set double precision,
    stop_point double precision,
    timestamp_support character varying(50)
);


--
-- Name: traj_vel_act; Type: TABLE; Schema: motion; Owner: -
--

CREATE TABLE motion.traj_vel_act (
    traj_id character varying(50),
    seg_id character varying(50),
    "timestamp" character varying(50),
    tcp_vel_act double precision
);


--
-- Name: traj_vel_cmd; Type: TABLE; Schema: motion; Owner: -
--

CREATE TABLE motion.traj_vel_cmd (
    traj_id character varying(50),
    seg_id character varying(50),
    "timestamp" character varying(50),
    tcp_vel_cmd double precision
);


--
-- Name: confidence_calibration; Type: TABLE; Schema: prognosis; Owner: -
--

CREATE TABLE prognosis.confidence_calibration (
    level text NOT NULL,
    entity_id text NOT NULL,
    traj_id text NOT NULL,
    split_role text NOT NULL,
    retrieval_strategy text DEFAULT 'decomposed'::text NOT NULL,
    calibration_tag text DEFAULT 'all'::text NOT NULL,
    config_stage integer DEFAULT 2 NOT NULL,
    p_actual double precision NOT NULL,
    p_predicted double precision NOT NULL,
    prediction_error double precision NOT NULL,
    sigma double precision NOT NULL,
    nonconformity_score double precision NOT NULL,
    d_min double precision,
    d_max double precision,
    d_normalized double precision,
    query_path_length double precision,
    neighbor_ids text[] DEFAULT '{}'::text[] NOT NULL,
    config_hash text NOT NULL,
    config_k integer NOT NULL,
    config_dtw_mode text NOT NULL,
    config_metric text NOT NULL,
    search_modes text NOT NULL,
    computed_at timestamp with time zone DEFAULT now() NOT NULL,
    p_dtw double precision,
    CONSTRAINT confidence_calibration_config_stage_check CHECK ((config_stage = ANY (ARRAY[1, 2]))),
    CONSTRAINT confidence_calibration_level_check CHECK ((level = ANY (ARRAY['segment'::text, 'trajectory'::text]))),
    CONSTRAINT confidence_calibration_split_role_check CHECK ((split_role = ANY (ARRAY['calibration'::text, 'test'::text])))
);


--
-- Name: confidence_info; Type: TABLE; Schema: prognosis; Owner: -
--

CREATE TABLE prognosis.confidence_info (
    calibration_tag text NOT NULL,
    key text NOT NULL,
    value double precision NOT NULL,
    n_samples integer,
    computed_at timestamp with time zone DEFAULT now() NOT NULL
);


--
-- Name: confidence_match_quality; Type: TABLE; Schema: prognosis; Owner: -
--

CREATE TABLE prognosis.confidence_match_quality (
    id integer NOT NULL,
    metric text NOT NULL,
    dtw_mode text NOT NULL,
    retrieval_strategy text DEFAULT 'decomposed'::text NOT NULL,
    level text NOT NULL,
    config_k integer NOT NULL,
    search_modes text NOT NULL,
    calibration_tag text DEFAULT 'all'::text NOT NULL,
    config_stage integer DEFAULT 2 NOT NULL,
    bucket integer NOT NULL,
    n_buckets integer DEFAULT 10 NOT NULL,
    d_min_lower double precision NOT NULL,
    d_min_upper double precision NOT NULL,
    mean_error double precision NOT NULL,
    median_error double precision NOT NULL,
    std_error double precision,
    n_samples integer NOT NULL,
    config_hash text NOT NULL,
    computed_at timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT confidence_match_quality_bucket_check CHECK ((bucket >= 1)),
    CONSTRAINT confidence_match_quality_level_check CHECK ((level = ANY (ARRAY['segment'::text, 'trajectory'::text])))
);


--
-- Name: confidence_match_quality_id_seq; Type: SEQUENCE; Schema: prognosis; Owner: -
--

CREATE SEQUENCE prognosis.confidence_match_quality_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: confidence_match_quality_id_seq; Type: SEQUENCE OWNED BY; Schema: prognosis; Owner: -
--

ALTER SEQUENCE prognosis.confidence_match_quality_id_seq OWNED BY prognosis.confidence_match_quality.id;


--
-- Name: confidence_quantiles; Type: TABLE; Schema: prognosis; Owner: -
--

CREATE TABLE prognosis.confidence_quantiles (
    id integer NOT NULL,
    level text NOT NULL,
    metric text NOT NULL,
    dtw_mode text NOT NULL,
    retrieval_strategy text NOT NULL,
    config_k integer NOT NULL,
    search_modes text NOT NULL,
    calibration_tag text DEFAULT 'all'::text NOT NULL,
    config_stage integer DEFAULT 2 NOT NULL,
    coverage double precision NOT NULL,
    quantile_value double precision NOT NULL,
    n_calibration integer NOT NULL,
    n_test integer,
    mae_calibration double precision,
    mae_test double precision,
    empirical_coverage double precision,
    mean_interval_width double precision,
    median_interval_width double precision,
    config_hash text NOT NULL,
    computed_at timestamp with time zone DEFAULT now() NOT NULL
);


--
-- Name: confidence_quantiles_id_seq; Type: SEQUENCE; Schema: prognosis; Owner: -
--

CREATE SEQUENCE prognosis.confidence_quantiles_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: confidence_quantiles_id_seq; Type: SEQUENCE OWNED BY; Schema: prognosis; Owner: -
--

ALTER SEQUENCE prognosis.confidence_quantiles_id_seq OWNED BY prognosis.confidence_quantiles.id;


--
-- Name: sim_joint_states; Type: TABLE; Schema: simulation; Owner: -
--

CREATE TABLE simulation.sim_joint_states (
    traj_id character varying,
    seg_id character varying,
    "timestamp" double precision,
    joint_1 double precision,
    joint_2 double precision,
    joint_3 double precision,
    joint_4 double precision,
    joint_5 double precision,
    joint_6 double precision
);


--
-- Name: sim_metadata; Type: TABLE; Schema: simulation; Owner: -
--

CREATE TABLE simulation.sim_metadata (
    traj_id character varying,
    seg_id character varying,
    movement_type character varying,
    duration double precision,
    weight double precision,
    length double precision,
    min_vel double precision,
    max_vel double precision,
    mean_vel double precision,
    median_vel double precision,
    std_vel double precision,
    min_accel double precision,
    max_accel double precision,
    mean_accel double precision,
    median_accel double precision,
    std_accel double precision,
    position_x double precision,
    position_y double precision,
    position_z double precision
);


--
-- Name: sim_orientation; Type: TABLE; Schema: simulation; Owner: -
--

CREATE TABLE simulation.sim_orientation (
    traj_id character varying,
    seg_id character varying,
    "timestamp" double precision,
    qx_cmd double precision,
    qy_cmd double precision,
    qz_cmd double precision,
    qw_cmd double precision
);


--
-- Name: sim_position; Type: TABLE; Schema: simulation; Owner: -
--

CREATE TABLE simulation.sim_position (
    traj_id character varying,
    seg_id character varying,
    "timestamp" double precision,
    x_cmd double precision,
    y_cmd double precision,
    z_cmd double precision
);


--
-- Name: sim_setpoints; Type: TABLE; Schema: simulation; Owner: -
--

CREATE TABLE simulation.sim_setpoints (
    traj_id character varying,
    seg_id character varying,
    x_reached double precision,
    y_reached double precision,
    z_reached double precision,
    qx_reached double precision,
    qy_reached double precision,
    qz_reached double precision,
    qw_reached double precision,
    x_support double precision,
    y_support double precision,
    z_support double precision,
    qx_support double precision,
    qy_support double precision,
    qz_support double precision,
    qw_support double precision,
    vel_set double precision,
    stop_point double precision
);


--
-- Name: sim_velocity; Type: TABLE; Schema: simulation; Owner: -
--

CREATE TABLE simulation.sim_velocity (
    traj_id character varying,
    seg_id character varying,
    "timestamp" double precision,
    tcp_vel_sim double precision
);


--
-- Name: confidence_match_quality id; Type: DEFAULT; Schema: prognosis; Owner: -
--

ALTER TABLE ONLY prognosis.confidence_match_quality ALTER COLUMN id SET DEFAULT nextval('prognosis.confidence_match_quality_id_seq'::regclass);


--
-- Name: confidence_quantiles id; Type: DEFAULT; Schema: prognosis; Owner: -
--

ALTER TABLE ONLY prognosis.confidence_quantiles ALTER COLUMN id SET DEFAULT nextval('prognosis.confidence_quantiles_id_seq'::regclass);


--
-- Name: acc_position acc_position_pkey; Type: CONSTRAINT; Schema: evaluation; Owner: -
--

ALTER TABLE ONLY evaluation.acc_position
    ADD CONSTRAINT acc_position_pkey PRIMARY KEY (segment_id);


--
-- Name: ed_info ed_info_pk; Type: CONSTRAINT; Schema: evaluation; Owner: -
--

ALTER TABLE ONLY evaluation.ed_info
    ADD CONSTRAINT ed_info_pk UNIQUE (seg_id);


--
-- Name: gd_info gd_info_pk; Type: CONSTRAINT; Schema: evaluation; Owner: -
--

ALTER TABLE ONLY evaluation.gd_info
    ADD CONSTRAINT gd_info_pk PRIMARY KEY (seg_id);


--
-- Name: qdtw_info qdtw_info_pk; Type: CONSTRAINT; Schema: evaluation; Owner: -
--

ALTER TABLE ONLY evaluation.qdtw_info
    ADD CONSTRAINT qdtw_info_pk PRIMARY KEY (seg_id);


--
-- Name: sidtw_info sidtw_info_pk; Type: CONSTRAINT; Schema: evaluation; Owner: -
--

ALTER TABLE ONLY evaluation.sidtw_info
    ADD CONSTRAINT sidtw_info_pk UNIQUE (seg_id);


--
-- Name: calibration_info calibration_info_pkey; Type: CONSTRAINT; Schema: motion; Owner: -
--

ALTER TABLE ONLY motion.calibration_info
    ADD CONSTRAINT calibration_info_pkey PRIMARY KEY (calibration_date, robot_model);


--
-- Name: robot_info robot_info_pk; Type: CONSTRAINT; Schema: motion; Owner: -
--

ALTER TABLE ONLY motion.robot_info
    ADD CONSTRAINT robot_info_pk PRIMARY KEY (robot_model);


--
-- Name: tag_info tag_info_pk; Type: CONSTRAINT; Schema: motion; Owner: -
--

ALTER TABLE ONLY motion.tag_info
    ADD CONSTRAINT tag_info_pk PRIMARY KEY (tag, robot);


--
-- Name: traj_embeddings traj_embeddings_pk; Type: CONSTRAINT; Schema: motion; Owner: -
--

ALTER TABLE ONLY motion.traj_embeddings
    ADD CONSTRAINT traj_embeddings_pk PRIMARY KEY (seg_id);


--
-- Name: traj_info traj_id_pkey; Type: CONSTRAINT; Schema: motion; Owner: -
--

ALTER TABLE ONLY motion.traj_info
    ADD CONSTRAINT traj_id_pkey PRIMARY KEY (traj_id);


--
-- Name: traj_metadata traj_metadata_pkey; Type: CONSTRAINT; Schema: motion; Owner: -
--

ALTER TABLE ONLY motion.traj_metadata
    ADD CONSTRAINT traj_metadata_pkey PRIMARY KEY (seg_id);


--
-- Name: confidence_calibration confidence_calibration_pkey; Type: CONSTRAINT; Schema: prognosis; Owner: -
--

ALTER TABLE ONLY prognosis.confidence_calibration
    ADD CONSTRAINT confidence_calibration_pkey PRIMARY KEY (level, entity_id, config_hash, calibration_tag, config_stage);


--
-- Name: confidence_info confidence_info_pkey; Type: CONSTRAINT; Schema: prognosis; Owner: -
--

ALTER TABLE ONLY prognosis.confidence_info
    ADD CONSTRAINT confidence_info_pkey PRIMARY KEY (calibration_tag, key);


--
-- Name: confidence_match_quality confidence_match_quality_metric_dtw_mode_retrieval_strategy_key; Type: CONSTRAINT; Schema: prognosis; Owner: -
--

ALTER TABLE ONLY prognosis.confidence_match_quality
    ADD CONSTRAINT confidence_match_quality_metric_dtw_mode_retrieval_strategy_key UNIQUE (metric, dtw_mode, retrieval_strategy, level, config_k, search_modes, calibration_tag, bucket, config_stage);


--
-- Name: confidence_match_quality confidence_match_quality_pkey; Type: CONSTRAINT; Schema: prognosis; Owner: -
--

ALTER TABLE ONLY prognosis.confidence_match_quality
    ADD CONSTRAINT confidence_match_quality_pkey PRIMARY KEY (id);


--
-- Name: confidence_quantiles confidence_quantiles_metric_dtw_mode_retrieval_strategy_lev_key; Type: CONSTRAINT; Schema: prognosis; Owner: -
--

ALTER TABLE ONLY prognosis.confidence_quantiles
    ADD CONSTRAINT confidence_quantiles_metric_dtw_mode_retrieval_strategy_lev_key UNIQUE (metric, dtw_mode, retrieval_strategy, level, config_k, search_modes, calibration_tag, coverage, config_stage);


--
-- Name: confidence_quantiles confidence_quantiles_pkey; Type: CONSTRAINT; Schema: prognosis; Owner: -
--

ALTER TABLE ONLY prognosis.confidence_quantiles
    ADD CONSTRAINT confidence_quantiles_pkey PRIMARY KEY (id);


--
-- Name: acc_position_traj_id; Type: INDEX; Schema: evaluation; Owner: -
--

CREATE INDEX acc_position_traj_id ON evaluation.acc_position USING btree (traj_id);


--
-- Name: ed_info_seg_id_index; Type: INDEX; Schema: evaluation; Owner: -
--

CREATE INDEX ed_info_seg_id_index ON evaluation.ed_info USING btree (seg_id);


--
-- Name: gd_evaluation_traj_id_points_order_index; Type: INDEX; Schema: evaluation; Owner: -
--

CREATE INDEX gd_evaluation_traj_id_points_order_index ON evaluation.gd_evaluation USING btree (traj_id, points_order);


--
-- Name: gd_info_traj_id_index; Type: INDEX; Schema: evaluation; Owner: -
--

CREATE INDEX gd_info_traj_id_index ON evaluation.gd_info USING btree (traj_id);


--
-- Name: idx_ed_deviation_traj_id_points_order; Type: INDEX; Schema: evaluation; Owner: -
--

CREATE INDEX idx_ed_deviation_traj_id_points_order ON evaluation.ed_evaluation USING btree (traj_id, points_order);


--
-- Name: idx_ed_info_traj_id; Type: INDEX; Schema: evaluation; Owner: -
--

CREATE INDEX idx_ed_info_traj_id ON evaluation.ed_info USING btree (traj_id);


--
-- Name: idx_sidtw_evaluation_traj_id_points_order; Type: INDEX; Schema: evaluation; Owner: -
--

CREATE INDEX idx_sidtw_evaluation_traj_id_points_order ON evaluation.sidtw_evaluation USING btree (traj_id, points_order);


--
-- Name: idx_sidtw_info_traj_id; Type: INDEX; Schema: evaluation; Owner: -
--

CREATE INDEX idx_sidtw_info_traj_id ON evaluation.sidtw_info USING btree (traj_id);


--
-- Name: idx_sidtw_seg_id_points_order; Type: INDEX; Schema: evaluation; Owner: -
--

CREATE INDEX idx_sidtw_seg_id_points_order ON evaluation.sidtw_evaluation USING btree (seg_id, points_order DESC);


--
-- Name: idx_sidtw_segment; Type: INDEX; Schema: evaluation; Owner: -
--

CREATE INDEX idx_sidtw_segment ON evaluation.sidtw_info USING btree (seg_id);


--
-- Name: qdtw_evaluation_traj_id_points_order_index; Type: INDEX; Schema: evaluation; Owner: -
--

CREATE INDEX qdtw_evaluation_traj_id_points_order_index ON evaluation.qdtw_evaluation USING btree (traj_id, points_order);


--
-- Name: qdtw_info_seg_id_index; Type: INDEX; Schema: evaluation; Owner: -
--

CREATE INDEX qdtw_info_seg_id_index ON evaluation.qdtw_info USING btree (seg_id);


--
-- Name: qdtw_info_traj_id_index; Type: INDEX; Schema: evaluation; Owner: -
--

CREATE INDEX qdtw_info_traj_id_index ON evaluation.qdtw_info USING btree (traj_id);


--
-- Name: idx_bahn_accel_soll_bahn_id_timestamp_index; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX idx_bahn_accel_soll_bahn_id_timestamp_index ON motion.traj_accel_cmd USING btree (traj_id, "timestamp");


--
-- Name: idx_bahn_orientation_soll_bahn_id_timestamp; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX idx_bahn_orientation_soll_bahn_id_timestamp ON motion.traj_orientation_cmd USING btree (traj_id, "timestamp");


--
-- Name: idx_bahn_position_soll_bahn_id_timestamp; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX idx_bahn_position_soll_bahn_id_timestamp ON motion.traj_position_cmd USING btree (traj_id, "timestamp");


--
-- Name: idx_bahn_twist_ist_bahn_id_timestamp; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX idx_bahn_twist_ist_bahn_id_timestamp ON motion.traj_vel_act USING btree (traj_id, "timestamp");


--
-- Name: idx_bahn_twist_soll_bahn_id_timestamp; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX idx_bahn_twist_soll_bahn_id_timestamp ON motion.traj_vel_cmd USING btree (traj_id, "timestamp");


--
-- Name: idx_joint_hnsw_bahn; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX idx_joint_hnsw_bahn ON motion.traj_embeddings USING hnsw (joint_embedding motion.vector_cosine_ops) WITH (m='16', ef_construction='64') WHERE ((seg_id)::text = (traj_id)::text);


--
-- Name: idx_joint_hnsw_seg; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX idx_joint_hnsw_seg ON motion.traj_embeddings USING hnsw (joint_embedding motion.vector_cosine_ops) WITH (m='16', ef_construction='64') WHERE ((seg_id)::text <> (traj_id)::text);


--
-- Name: idx_meta_hnsw_bahn; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX idx_meta_hnsw_bahn ON motion.traj_embeddings USING hnsw (metadata_embedding motion.vector_cosine_ops) WITH (m='16', ef_construction='64') WHERE ((seg_id)::text = (traj_id)::text);


--
-- Name: idx_meta_hnsw_seg; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX idx_meta_hnsw_seg ON motion.traj_embeddings USING hnsw (metadata_embedding motion.vector_cosine_ops) WITH (m='16', ef_construction='64') WHERE ((seg_id)::text <> (traj_id)::text);


--
-- Name: idx_metadata_acceleration_profile; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX idx_metadata_acceleration_profile ON motion.traj_metadata USING btree (min_accel, max_accel, mean_accel, std_accel) WHERE ((min_accel IS NOT NULL) AND (max_accel IS NOT NULL) AND (mean_accel IS NOT NULL) AND (std_accel IS NOT NULL));


--
-- Name: idx_metadata_position_xyz; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX idx_metadata_position_xyz ON motion.traj_metadata USING btree (position_x, position_y, position_z);


--
-- Name: idx_metadata_velocity_profile; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX idx_metadata_velocity_profile ON motion.traj_metadata USING btree (mean_vel, max_vel, std_vel) WHERE ((mean_vel IS NOT NULL) AND (max_vel IS NOT NULL) AND (std_vel IS NOT NULL));


--
-- Name: idx_ori_hnsw_bahn; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX idx_ori_hnsw_bahn ON motion.traj_embeddings USING hnsw (orientation_embedding motion.vector_cosine_ops) WITH (m='16', ef_construction='64') WHERE ((seg_id)::text = (traj_id)::text);


--
-- Name: idx_ori_hnsw_seg; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX idx_ori_hnsw_seg ON motion.traj_embeddings USING hnsw (orientation_embedding motion.vector_cosine_ops) WITH (m='16', ef_construction='64') WHERE ((seg_id)::text <> (traj_id)::text);


--
-- Name: idx_pos_hnsw_bahn; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX idx_pos_hnsw_bahn ON motion.traj_embeddings USING hnsw (position_embedding motion.vector_cosine_ops) WITH (m='16', ef_construction='64') WHERE ((seg_id)::text = (traj_id)::text);


--
-- Name: idx_pos_hnsw_seg; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX idx_pos_hnsw_seg ON motion.traj_embeddings USING hnsw (position_embedding motion.vector_cosine_ops) WITH (m='16', ef_construction='64') WHERE ((seg_id)::text <> (traj_id)::text);


--
-- Name: idx_traj_accel_act_traj_id_timestamp; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX idx_traj_accel_act_traj_id_timestamp ON motion.traj_accel_act USING btree (traj_id, "timestamp");


--
-- Name: idx_traj_info_recording_date_traj_id; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX idx_traj_info_recording_date_traj_id ON motion.traj_info USING btree (recording_date DESC, traj_id);


--
-- Name: idx_traj_info_traj_id; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX idx_traj_info_traj_id ON motion.traj_info USING btree (traj_id);


--
-- Name: idx_traj_joint_states_traj_id_timestamp; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX idx_traj_joint_states_traj_id_timestamp ON motion.traj_joint_states USING btree (traj_id, "timestamp");


--
-- Name: idx_traj_joint_states_traj_seg_tsb; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX idx_traj_joint_states_traj_seg_tsb ON motion.traj_joint_states USING btree (traj_id, seg_id, (("timestamp")::bigint) DESC);


--
-- Name: idx_traj_pose_act_traj_id_timestamp; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX idx_traj_pose_act_traj_id_timestamp ON motion.traj_pose_act USING btree (traj_id, "timestamp");


--
-- Name: idx_traj_pose_raw_act_traj_id_timestamp; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX idx_traj_pose_raw_act_traj_id_timestamp ON motion.traj_pose_act_raw USING btree (traj_id, "timestamp");


--
-- Name: idx_traj_setpoints_traj_id_timestamp; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX idx_traj_setpoints_traj_id_timestamp ON motion.traj_setpoints USING btree (traj_id, "timestamp");


--
-- Name: idx_vel_hnsw_bahn; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX idx_vel_hnsw_bahn ON motion.traj_embeddings USING hnsw (velocity_embedding motion.vector_cosine_ops) WITH (m='16', ef_construction='64') WHERE ((seg_id)::text = (traj_id)::text);


--
-- Name: idx_vel_hnsw_seg; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX idx_vel_hnsw_seg ON motion.traj_embeddings USING hnsw (velocity_embedding motion.vector_cosine_ops) WITH (m='16', ef_construction='64') WHERE ((seg_id)::text <> (traj_id)::text);


--
-- Name: traj_joint_states_seg_id_timestamp_index; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX traj_joint_states_seg_id_timestamp_index ON motion.traj_joint_states USING btree (seg_id, "timestamp");


--
-- Name: traj_metadata_traj_id_index; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX traj_metadata_traj_id_index ON motion.traj_metadata USING btree (traj_id);


--
-- Name: traj_orientation_cmd_seg_id_timestamp_index; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX traj_orientation_cmd_seg_id_timestamp_index ON motion.traj_orientation_cmd USING btree (seg_id, "timestamp");


--
-- Name: traj_pose_act_traj_id_index; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX traj_pose_act_traj_id_index ON motion.traj_pose_act USING btree (traj_id);


--
-- Name: traj_position_cmd_seg_id_timestamp_index; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX traj_position_cmd_seg_id_timestamp_index ON motion.traj_position_cmd USING btree (seg_id, "timestamp");


--
-- Name: traj_setpoints_seg_id_timestamp_index; Type: INDEX; Schema: motion; Owner: -
--

CREATE INDEX traj_setpoints_seg_id_timestamp_index ON motion.traj_setpoints USING btree (seg_id, "timestamp");


--
-- Name: idx_cc_lookup; Type: INDEX; Schema: prognosis; Owner: -
--

CREATE INDEX idx_cc_lookup ON prognosis.confidence_calibration USING btree (config_hash, calibration_tag, split_role, config_stage, level);


--
-- Name: idx_cmq_lookup; Type: INDEX; Schema: prognosis; Owner: -
--

CREATE INDEX idx_cmq_lookup ON prognosis.confidence_match_quality USING btree (metric, dtw_mode, retrieval_strategy, level, config_k, search_modes, calibration_tag, config_stage);


--
-- Name: idx_cq_lookup; Type: INDEX; Schema: prognosis; Owner: -
--

CREATE INDEX idx_cq_lookup ON prognosis.confidence_quantiles USING btree (metric, dtw_mode, retrieval_strategy, level, config_k, search_modes, calibration_tag, coverage, config_stage);


--
-- Name: idx_sim_joint_states_seg_id_timestamp; Type: INDEX; Schema: simulation; Owner: -
--

CREATE INDEX idx_sim_joint_states_seg_id_timestamp ON simulation.sim_joint_states USING btree (seg_id, "timestamp");


--
-- Name: idx_sim_joint_states_traj_id_timestamp; Type: INDEX; Schema: simulation; Owner: -
--

CREATE INDEX idx_sim_joint_states_traj_id_timestamp ON simulation.sim_joint_states USING btree (traj_id, "timestamp");


--
-- Name: idx_sim_metadata_acceleration_profile; Type: INDEX; Schema: simulation; Owner: -
--

CREATE INDEX idx_sim_metadata_acceleration_profile ON simulation.sim_metadata USING btree (min_accel, max_accel, mean_accel, std_accel) WHERE ((min_accel IS NOT NULL) AND (max_accel IS NOT NULL) AND (mean_accel IS NOT NULL) AND (std_accel IS NOT NULL));


--
-- Name: idx_sim_metadata_position_xyz; Type: INDEX; Schema: simulation; Owner: -
--

CREATE INDEX idx_sim_metadata_position_xyz ON simulation.sim_metadata USING btree (position_x, position_y, position_z);


--
-- Name: idx_sim_metadata_seg_id; Type: INDEX; Schema: simulation; Owner: -
--

CREATE INDEX idx_sim_metadata_seg_id ON simulation.sim_metadata USING btree (seg_id);


--
-- Name: idx_sim_metadata_traj_id; Type: INDEX; Schema: simulation; Owner: -
--

CREATE INDEX idx_sim_metadata_traj_id ON simulation.sim_metadata USING btree (traj_id);


--
-- Name: idx_sim_metadata_velocity_profile; Type: INDEX; Schema: simulation; Owner: -
--

CREATE INDEX idx_sim_metadata_velocity_profile ON simulation.sim_metadata USING btree (min_vel, max_vel, mean_vel, std_vel) WHERE ((min_vel IS NOT NULL) AND (max_vel IS NOT NULL) AND (mean_vel IS NOT NULL) AND (std_vel IS NOT NULL));


--
-- Name: idx_sim_orientation_seg_id_timestamp; Type: INDEX; Schema: simulation; Owner: -
--

CREATE INDEX idx_sim_orientation_seg_id_timestamp ON simulation.sim_orientation USING btree (seg_id, "timestamp");


--
-- Name: idx_sim_orientation_traj_id_timestamp; Type: INDEX; Schema: simulation; Owner: -
--

CREATE INDEX idx_sim_orientation_traj_id_timestamp ON simulation.sim_orientation USING btree (traj_id, "timestamp");


--
-- Name: idx_sim_position_seg_id_timestamp; Type: INDEX; Schema: simulation; Owner: -
--

CREATE INDEX idx_sim_position_seg_id_timestamp ON simulation.sim_position USING btree (seg_id, "timestamp");


--
-- Name: idx_sim_position_traj_id_timestamp; Type: INDEX; Schema: simulation; Owner: -
--

CREATE INDEX idx_sim_position_traj_id_timestamp ON simulation.sim_position USING btree (traj_id, "timestamp");


--
-- Name: idx_sim_setpoints_seg_id; Type: INDEX; Schema: simulation; Owner: -
--

CREATE INDEX idx_sim_setpoints_seg_id ON simulation.sim_setpoints USING btree (seg_id);


--
-- Name: idx_sim_setpoints_traj_id; Type: INDEX; Schema: simulation; Owner: -
--

CREATE INDEX idx_sim_setpoints_traj_id ON simulation.sim_setpoints USING btree (traj_id);


--
-- Name: idx_sim_velocity_seg_id_timestamp; Type: INDEX; Schema: simulation; Owner: -
--

CREATE INDEX idx_sim_velocity_seg_id_timestamp ON simulation.sim_velocity USING btree (seg_id, "timestamp");


--
-- Name: idx_sim_velocity_traj_id_timestamp; Type: INDEX; Schema: simulation; Owner: -
--

CREATE INDEX idx_sim_velocity_traj_id_timestamp ON simulation.sim_velocity USING btree (traj_id, "timestamp");


--
-- Name: acc_position fk_acc_position_traj_info; Type: FK CONSTRAINT; Schema: evaluation; Owner: -
--

ALTER TABLE ONLY evaluation.acc_position
    ADD CONSTRAINT fk_acc_position_traj_info FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: ed_evaluation fk_ed_eval_traj_info; Type: FK CONSTRAINT; Schema: evaluation; Owner: -
--

ALTER TABLE ONLY evaluation.ed_evaluation
    ADD CONSTRAINT fk_ed_eval_traj_info FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: ed_info fk_ed_info_traj_info; Type: FK CONSTRAINT; Schema: evaluation; Owner: -
--

ALTER TABLE ONLY evaluation.ed_info
    ADD CONSTRAINT fk_ed_info_traj_info FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: sidtw_evaluation fk_sidtw_evaluation_traj_info; Type: FK CONSTRAINT; Schema: evaluation; Owner: -
--

ALTER TABLE ONLY evaluation.sidtw_evaluation
    ADD CONSTRAINT fk_sidtw_evaluation_traj_info FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: sidtw_info fk_sidtw_info_traj_info; Type: FK CONSTRAINT; Schema: evaluation; Owner: -
--

ALTER TABLE ONLY evaluation.sidtw_info
    ADD CONSTRAINT fk_sidtw_info_traj_info FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: gd_evaluation gd_evaluation_traj_info_traj_id_fk; Type: FK CONSTRAINT; Schema: evaluation; Owner: -
--

ALTER TABLE ONLY evaluation.gd_evaluation
    ADD CONSTRAINT gd_evaluation_traj_info_traj_id_fk FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: gd_info gd_info_traj_info_traj_id_fk; Type: FK CONSTRAINT; Schema: evaluation; Owner: -
--

ALTER TABLE ONLY evaluation.gd_info
    ADD CONSTRAINT gd_info_traj_info_traj_id_fk FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: qdtw_evaluation qdtw_evaluation_traj_info_traj_id_fk; Type: FK CONSTRAINT; Schema: evaluation; Owner: -
--

ALTER TABLE ONLY evaluation.qdtw_evaluation
    ADD CONSTRAINT qdtw_evaluation_traj_info_traj_id_fk FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: qdtw_info qdtw_info_traj_info_traj_id_fk; Type: FK CONSTRAINT; Schema: evaluation; Owner: -
--

ALTER TABLE ONLY evaluation.qdtw_info
    ADD CONSTRAINT qdtw_info_traj_info_traj_id_fk FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: traj_accel_act fk_bahn_accel_ist_bahn_info; Type: FK CONSTRAINT; Schema: motion; Owner: -
--

ALTER TABLE ONLY motion.traj_accel_act
    ADD CONSTRAINT fk_bahn_accel_ist_bahn_info FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: traj_position_cmd fk_bahn_position_soll_bahn_info; Type: FK CONSTRAINT; Schema: motion; Owner: -
--

ALTER TABLE ONLY motion.traj_position_cmd
    ADD CONSTRAINT fk_bahn_position_soll_bahn_info FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: traj_vel_act fk_bahn_twist_ist_bahn_info; Type: FK CONSTRAINT; Schema: motion; Owner: -
--

ALTER TABLE ONLY motion.traj_vel_act
    ADD CONSTRAINT fk_bahn_twist_ist_bahn_info FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: traj_vel_cmd fk_bahn_twist_soll_bahn_info; Type: FK CONSTRAINT; Schema: motion; Owner: -
--

ALTER TABLE ONLY motion.traj_vel_cmd
    ADD CONSTRAINT fk_bahn_twist_soll_bahn_info FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: traj_accel_cmd fk_traj_accel_cmd_traj_info; Type: FK CONSTRAINT; Schema: motion; Owner: -
--

ALTER TABLE ONLY motion.traj_accel_cmd
    ADD CONSTRAINT fk_traj_accel_cmd_traj_info FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: traj_joint_states fk_traj_joint_states_traj_info; Type: FK CONSTRAINT; Schema: motion; Owner: -
--

ALTER TABLE ONLY motion.traj_joint_states
    ADD CONSTRAINT fk_traj_joint_states_traj_info FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: traj_orientation_cmd fk_traj_orientation_cmd_traj_info; Type: FK CONSTRAINT; Schema: motion; Owner: -
--

ALTER TABLE ONLY motion.traj_orientation_cmd
    ADD CONSTRAINT fk_traj_orientation_cmd_traj_info FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: traj_pose_act fk_traj_pose_act_traj_info; Type: FK CONSTRAINT; Schema: motion; Owner: -
--

ALTER TABLE ONLY motion.traj_pose_act
    ADD CONSTRAINT fk_traj_pose_act_traj_info FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: traj_pose_act_raw fk_traj_pose_act_traj_info; Type: FK CONSTRAINT; Schema: motion; Owner: -
--

ALTER TABLE ONLY motion.traj_pose_act_raw
    ADD CONSTRAINT fk_traj_pose_act_traj_info FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: traj_setpoints fk_traj_setpoints_traj_info; Type: FK CONSTRAINT; Schema: motion; Owner: -
--

ALTER TABLE ONLY motion.traj_setpoints
    ADD CONSTRAINT fk_traj_setpoints_traj_info FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: traj_embeddings traj_embeddings_traj_info_traj_id_fk; Type: FK CONSTRAINT; Schema: motion; Owner: -
--

ALTER TABLE ONLY motion.traj_embeddings
    ADD CONSTRAINT traj_embeddings_traj_info_traj_id_fk FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: traj_metadata traj_metadata_traj_info_traj_id_fk; Type: FK CONSTRAINT; Schema: motion; Owner: -
--

ALTER TABLE ONLY motion.traj_metadata
    ADD CONSTRAINT traj_metadata_traj_info_traj_id_fk FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: sim_joint_states sim_joint_states_traj_id_fkey; Type: FK CONSTRAINT; Schema: simulation; Owner: -
--

ALTER TABLE ONLY simulation.sim_joint_states
    ADD CONSTRAINT sim_joint_states_traj_id_fkey FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: sim_metadata sim_metadata_traj_id_fkey; Type: FK CONSTRAINT; Schema: simulation; Owner: -
--

ALTER TABLE ONLY simulation.sim_metadata
    ADD CONSTRAINT sim_metadata_traj_id_fkey FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: sim_orientation sim_orientation_traj_id_fkey; Type: FK CONSTRAINT; Schema: simulation; Owner: -
--

ALTER TABLE ONLY simulation.sim_orientation
    ADD CONSTRAINT sim_orientation_traj_id_fkey FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: sim_position sim_position_traj_id_fkey; Type: FK CONSTRAINT; Schema: simulation; Owner: -
--

ALTER TABLE ONLY simulation.sim_position
    ADD CONSTRAINT sim_position_traj_id_fkey FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: sim_setpoints sim_setpoints_traj_id_fkey; Type: FK CONSTRAINT; Schema: simulation; Owner: -
--

ALTER TABLE ONLY simulation.sim_setpoints
    ADD CONSTRAINT sim_setpoints_traj_id_fkey FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: sim_velocity sim_velocity_traj_id_fkey; Type: FK CONSTRAINT; Schema: simulation; Owner: -
--

ALTER TABLE ONLY simulation.sim_velocity
    ADD CONSTRAINT sim_velocity_traj_id_fkey FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- PostgreSQL database dump complete
--

\unrestrict 2VVHaAkxeOTFj3RznLQbXimkJvHgtrWySkKlQbaqRv4yowg2HyI22D22WMRQ3Vz

