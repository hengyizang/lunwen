--
-- PostgreSQL database dump
--

\restrict v0kXG156jrszZaadK7eHBA3Ad2NMgV4FrtJb0auad0ONOT8wGFPwSIeNGBW6xdJ

-- Dumped from database version 16.11 (Ubuntu 16.11-1.pgdg22.04+1)
-- Dumped by pg_dump version 16.11 (Ubuntu 16.11-1.pgdg22.04+1)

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
-- Name: evaluation; Type: SCHEMA; Schema: -; Owner: postgres
--

CREATE SCHEMA evaluation;


ALTER SCHEMA evaluation OWNER TO postgres;

--
-- Name: motion; Type: SCHEMA; Schema: -; Owner: postgres
--

CREATE SCHEMA motion;


ALTER SCHEMA motion OWNER TO postgres;

--
-- Name: vector; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS vector WITH SCHEMA motion;


--
-- Name: EXTENSION vector; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION vector IS 'vector data type and ivfflat and hnsw access methods';


SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: ed_evaluation; Type: TABLE; Schema: evaluation; Owner: postgres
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


ALTER TABLE evaluation.ed_evaluation OWNER TO postgres;

--
-- Name: ed_info; Type: TABLE; Schema: evaluation; Owner: postgres
--

CREATE TABLE evaluation.ed_info (
    traj_id character varying,
    seg_id character varying,
    euclidean_min_distance numeric,
    euclidean_max_distance numeric,
    euclidean_average_distance numeric,
    euclidean_standard_deviation numeric
);


ALTER TABLE evaluation.ed_info OWNER TO postgres;

--
-- Name: gd_evaluation; Type: TABLE; Schema: evaluation; Owner: postgres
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


ALTER TABLE evaluation.gd_evaluation OWNER TO postgres;

--
-- Name: gd_info; Type: TABLE; Schema: evaluation; Owner: postgres
--

CREATE TABLE evaluation.gd_info (
    traj_id character varying,
    seg_id character varying NOT NULL,
    gd_min_distance numeric,
    gd_max_distance numeric,
    gd_average_distance numeric,
    gd_standard_deviation numeric
);


ALTER TABLE evaluation.gd_info OWNER TO postgres;

--
-- Name: qdtw_evaluation; Type: TABLE; Schema: evaluation; Owner: postgres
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


ALTER TABLE evaluation.qdtw_evaluation OWNER TO postgres;

--
-- Name: qdtw_info; Type: TABLE; Schema: evaluation; Owner: postgres
--

CREATE TABLE evaluation.qdtw_info (
    traj_id character varying,
    seg_id character varying NOT NULL,
    qdtw_min_distance numeric,
    qdtw_max_distance numeric,
    qdtw_average_distance numeric,
    qdtw_standard_deviation numeric
);


ALTER TABLE evaluation.qdtw_info OWNER TO postgres;

--
-- Name: sidtw_evaluation; Type: TABLE; Schema: evaluation; Owner: postgres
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


ALTER TABLE evaluation.sidtw_evaluation OWNER TO postgres;

--
-- Name: sidtw_info; Type: TABLE; Schema: evaluation; Owner: postgres
--

CREATE TABLE evaluation.sidtw_info (
    traj_id character varying,
    seg_id character varying,
    sidtw_min_distance numeric,
    sidtw_max_distance numeric,
    sidtw_average_distance numeric,
    sidtw_standard_deviation numeric
);


ALTER TABLE evaluation.sidtw_info OWNER TO postgres;

--
-- Name: robot_info; Type: TABLE; Schema: motion; Owner: postgres
--

CREATE TABLE motion.robot_info (
    robot_model character varying NOT NULL,
    location character varying,
    model_year integer,
    max_payload double precision,
    vel_max double precision,
    accel_max double precision,
    workspace_max_x double precision,
    workspace_max_y double precision,
    workspace_max_z double precision,
    workspace_min_x double precision,
    workspace_min_y double precision,
    workspace_min_z double precision,
    firmware character varying,
    description character varying,
    axes integer
);


ALTER TABLE motion.robot_info OWNER TO postgres;

--
-- Name: traj_accel_act; Type: TABLE; Schema: motion; Owner: postgres
--

CREATE TABLE motion.traj_accel_act (
    traj_id character varying(50),
    seg_id character varying(50),
    "timestamp" character varying(50),
    tcp_accel_act double precision
);


ALTER TABLE motion.traj_accel_act OWNER TO postgres;

--
-- Name: traj_accel_cmd; Type: TABLE; Schema: motion; Owner: postgres
--

CREATE TABLE motion.traj_accel_cmd (
    traj_id character varying,
    seg_id character varying,
    "timestamp" character varying,
    tcp_accel_cmd double precision
);


ALTER TABLE motion.traj_accel_cmd OWNER TO postgres;

--
-- Name: traj_embeddings; Type: TABLE; Schema: motion; Owner: postgres
--

CREATE TABLE motion.traj_embeddings (
    seg_id character varying NOT NULL,
    traj_id character varying,
    joint_embedding motion.vector(60),
    position_embedding motion.vector(30),
    orientation_embedding motion.vector(30),
    velocity_embedding motion.vector(30),
    metadata_embedding motion.vector(14)
);


ALTER TABLE motion.traj_embeddings OWNER TO postgres;

--
-- Name: traj_info; Type: TABLE; Schema: motion; Owner: postgres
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
    setted_velocity double precision,
    stop_point numeric,
    wait_time double precision
);


ALTER TABLE motion.traj_info OWNER TO postgres;

--
-- Name: traj_joint_states; Type: TABLE; Schema: motion; Owner: postgres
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


ALTER TABLE motion.traj_joint_states OWNER TO postgres;

--
-- Name: traj_metadata; Type: TABLE; Schema: motion; Owner: postgres
--

CREATE TABLE motion.traj_metadata (
    seg_id character varying(50) NOT NULL,
    traj_id character varying(50) NOT NULL,
    movement_type character varying(20),
    duration double precision,
    weight double precision,
    length double precision,
    min_vel_act double precision,
    max_vel_act double precision,
    mean_vel_act double precision,
    median_vel_act double precision,
    std_vel_act double precision,
    min_accel_act double precision,
    max_accel_act double precision,
    mean_accel_act double precision,
    median_accel_act double precision,
    std_accel_act double precision,
    position_x double precision,
    position_y double precision,
    position_z double precision
);


ALTER TABLE motion.traj_metadata OWNER TO postgres;

--
-- Name: traj_orientation_cmd; Type: TABLE; Schema: motion; Owner: postgres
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


ALTER TABLE motion.traj_orientation_cmd OWNER TO postgres;

--
-- Name: traj_pose_act; Type: TABLE; Schema: motion; Owner: postgres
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


ALTER TABLE motion.traj_pose_act OWNER TO postgres;

--
-- Name: traj_pose_act_raw; Type: TABLE; Schema: motion; Owner: postgres
--

CREATE TABLE motion.traj_pose_act_raw (
    traj_id character varying(50),
    segment_id character varying(50),
    "timestamp" character varying(50),
    x_raw_act double precision,
    y_raw_act double precision,
    z_raw_act double precision,
    qx_raw_act double precision,
    qy_raw_act double precision,
    qz_raw_act double precision,
    qw_raw_act double precision
);


ALTER TABLE motion.traj_pose_act_raw OWNER TO postgres;

--
-- Name: traj_position_cmd; Type: TABLE; Schema: motion; Owner: postgres
--

CREATE TABLE motion.traj_position_cmd (
    traj_id character varying(50),
    seg_id character varying(50),
    "timestamp" character varying(50),
    x_cmd double precision,
    y_cmd double precision,
    z_cmd double precision
);


ALTER TABLE motion.traj_position_cmd OWNER TO postgres;

--
-- Name: traj_setpoints; Type: TABLE; Schema: motion; Owner: postgres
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
    qw_reached double precision
);


ALTER TABLE motion.traj_setpoints OWNER TO postgres;

--
-- Name: traj_vel_act; Type: TABLE; Schema: motion; Owner: postgres
--

CREATE TABLE motion.traj_vel_act (
    traj_id character varying(50),
    seg_id character varying(50),
    "timestamp" character varying(50),
    tcp_vel_act double precision
);


ALTER TABLE motion.traj_vel_act OWNER TO postgres;

--
-- Name: traj_vel_cmd; Type: TABLE; Schema: motion; Owner: postgres
--

CREATE TABLE motion.traj_vel_cmd (
    traj_id character varying(50),
    seg_id character varying(50),
    "timestamp" character varying(50),
    tcp_vel_cmd double precision
);


ALTER TABLE motion.traj_vel_cmd OWNER TO postgres;

--
-- Name: ed_info ed_info_pk; Type: CONSTRAINT; Schema: evaluation; Owner: postgres
--

ALTER TABLE ONLY evaluation.ed_info
    ADD CONSTRAINT ed_info_pk UNIQUE (seg_id);


--
-- Name: gd_info gd_info_pk; Type: CONSTRAINT; Schema: evaluation; Owner: postgres
--

ALTER TABLE ONLY evaluation.gd_info
    ADD CONSTRAINT gd_info_pk PRIMARY KEY (seg_id);


--
-- Name: qdtw_info qdtw_info_pk; Type: CONSTRAINT; Schema: evaluation; Owner: postgres
--

ALTER TABLE ONLY evaluation.qdtw_info
    ADD CONSTRAINT qdtw_info_pk PRIMARY KEY (seg_id);


--
-- Name: sidtw_info sidtw_info_pk; Type: CONSTRAINT; Schema: evaluation; Owner: postgres
--

ALTER TABLE ONLY evaluation.sidtw_info
    ADD CONSTRAINT sidtw_info_pk UNIQUE (seg_id);


--
-- Name: robot_info robot_info_pk; Type: CONSTRAINT; Schema: motion; Owner: postgres
--

ALTER TABLE ONLY motion.robot_info
    ADD CONSTRAINT robot_info_pk PRIMARY KEY (robot_model);


--
-- Name: traj_embeddings traj_embeddings_pk; Type: CONSTRAINT; Schema: motion; Owner: postgres
--

ALTER TABLE ONLY motion.traj_embeddings
    ADD CONSTRAINT traj_embeddings_pk PRIMARY KEY (seg_id);


--
-- Name: traj_info traj_id_pkey; Type: CONSTRAINT; Schema: motion; Owner: postgres
--

ALTER TABLE ONLY motion.traj_info
    ADD CONSTRAINT traj_id_pkey PRIMARY KEY (traj_id);


--
-- Name: traj_metadata traj_metadata_pkey; Type: CONSTRAINT; Schema: motion; Owner: postgres
--

ALTER TABLE ONLY motion.traj_metadata
    ADD CONSTRAINT traj_metadata_pkey PRIMARY KEY (seg_id);


--
-- Name: ed_info_seg_id_index; Type: INDEX; Schema: evaluation; Owner: postgres
--

CREATE INDEX ed_info_seg_id_index ON evaluation.ed_info USING btree (seg_id);


--
-- Name: gd_evaluation_traj_id_points_order_index; Type: INDEX; Schema: evaluation; Owner: postgres
--

CREATE INDEX gd_evaluation_traj_id_points_order_index ON evaluation.gd_evaluation USING btree (traj_id, points_order);


--
-- Name: gd_info_traj_id_index; Type: INDEX; Schema: evaluation; Owner: postgres
--

CREATE INDEX gd_info_traj_id_index ON evaluation.gd_info USING btree (traj_id);


--
-- Name: idx_ed_deviation_traj_id_points_order; Type: INDEX; Schema: evaluation; Owner: postgres
--

CREATE INDEX idx_ed_deviation_traj_id_points_order ON evaluation.ed_evaluation USING btree (traj_id, points_order);


--
-- Name: idx_ed_info_traj_id; Type: INDEX; Schema: evaluation; Owner: postgres
--

CREATE INDEX idx_ed_info_traj_id ON evaluation.ed_info USING btree (traj_id);


--
-- Name: idx_sidtw_evaluation_traj_id_points_order; Type: INDEX; Schema: evaluation; Owner: postgres
--

CREATE INDEX idx_sidtw_evaluation_traj_id_points_order ON evaluation.sidtw_evaluation USING btree (traj_id, points_order);


--
-- Name: idx_sidtw_info_traj_id; Type: INDEX; Schema: evaluation; Owner: postgres
--

CREATE INDEX idx_sidtw_info_traj_id ON evaluation.sidtw_info USING btree (traj_id);


--
-- Name: idx_sidtw_segment; Type: INDEX; Schema: evaluation; Owner: postgres
--

CREATE INDEX idx_sidtw_segment ON evaluation.sidtw_info USING btree (seg_id);


--
-- Name: qdtw_evaluation_traj_id_points_order_index; Type: INDEX; Schema: evaluation; Owner: postgres
--

CREATE INDEX qdtw_evaluation_traj_id_points_order_index ON evaluation.qdtw_evaluation USING btree (traj_id, points_order);


--
-- Name: qdtw_info_seg_id_index; Type: INDEX; Schema: evaluation; Owner: postgres
--

CREATE INDEX qdtw_info_seg_id_index ON evaluation.qdtw_info USING btree (seg_id);


--
-- Name: qdtw_info_traj_id_index; Type: INDEX; Schema: evaluation; Owner: postgres
--

CREATE INDEX qdtw_info_traj_id_index ON evaluation.qdtw_info USING btree (traj_id);


--
-- Name: idx_bahn_accel_soll_bahn_id_timestamp_index; Type: INDEX; Schema: motion; Owner: postgres
--

CREATE INDEX idx_bahn_accel_soll_bahn_id_timestamp_index ON motion.traj_accel_cmd USING btree (traj_id, "timestamp");


--
-- Name: idx_bahn_orientation_soll_bahn_id_timestamp; Type: INDEX; Schema: motion; Owner: postgres
--

CREATE INDEX idx_bahn_orientation_soll_bahn_id_timestamp ON motion.traj_orientation_cmd USING btree (traj_id, "timestamp");


--
-- Name: idx_bahn_position_soll_bahn_id_timestamp; Type: INDEX; Schema: motion; Owner: postgres
--

CREATE INDEX idx_bahn_position_soll_bahn_id_timestamp ON motion.traj_position_cmd USING btree (traj_id, "timestamp");


--
-- Name: idx_bahn_twist_ist_bahn_id_timestamp; Type: INDEX; Schema: motion; Owner: postgres
--

CREATE INDEX idx_bahn_twist_ist_bahn_id_timestamp ON motion.traj_vel_act USING btree (traj_id, "timestamp");


--
-- Name: idx_bahn_twist_soll_bahn_id_timestamp; Type: INDEX; Schema: motion; Owner: postgres
--

CREATE INDEX idx_bahn_twist_soll_bahn_id_timestamp ON motion.traj_vel_cmd USING btree (traj_id, "timestamp");


--
-- Name: idx_joint_hnsw_bahn; Type: INDEX; Schema: motion; Owner: postgres
--

CREATE INDEX idx_joint_hnsw_bahn ON motion.traj_embeddings USING hnsw (joint_embedding motion.vector_cosine_ops) WITH (m='16', ef_construction='64') WHERE ((seg_id)::text = (traj_id)::text);


--
-- Name: idx_joint_hnsw_seg; Type: INDEX; Schema: motion; Owner: postgres
--

CREATE INDEX idx_joint_hnsw_seg ON motion.traj_embeddings USING hnsw (joint_embedding motion.vector_cosine_ops) WITH (m='16', ef_construction='64') WHERE ((seg_id)::text <> (traj_id)::text);


--
-- Name: idx_meta_hnsw_bahn; Type: INDEX; Schema: motion; Owner: postgres
--

CREATE INDEX idx_meta_hnsw_bahn ON motion.traj_embeddings USING hnsw (metadata_embedding motion.vector_cosine_ops) WITH (m='16', ef_construction='64') WHERE ((seg_id)::text = (traj_id)::text);


--
-- Name: idx_meta_hnsw_seg; Type: INDEX; Schema: motion; Owner: postgres
--

CREATE INDEX idx_meta_hnsw_seg ON motion.traj_embeddings USING hnsw (metadata_embedding motion.vector_cosine_ops) WITH (m='16', ef_construction='64') WHERE ((seg_id)::text <> (traj_id)::text);


--
-- Name: idx_metadata_acceleration_profile; Type: INDEX; Schema: motion; Owner: postgres
--

CREATE INDEX idx_metadata_acceleration_profile ON motion.traj_metadata USING btree (min_accel_act, max_accel_act, mean_accel_act, std_accel_act) WHERE ((min_accel_act IS NOT NULL) AND (max_accel_act IS NOT NULL) AND (mean_accel_act IS NOT NULL) AND (std_accel_act IS NOT NULL));


--
-- Name: idx_metadata_position_xyz; Type: INDEX; Schema: motion; Owner: postgres
--

CREATE INDEX idx_metadata_position_xyz ON motion.traj_metadata USING btree (position_x, position_y, position_z);


--
-- Name: idx_metadata_velocity_profile; Type: INDEX; Schema: motion; Owner: postgres
--

CREATE INDEX idx_metadata_velocity_profile ON motion.traj_metadata USING btree (mean_vel_act, max_vel_act, std_vel_act) WHERE ((mean_vel_act IS NOT NULL) AND (max_vel_act IS NOT NULL) AND (std_vel_act IS NOT NULL));


--
-- Name: idx_ori_hnsw_bahn; Type: INDEX; Schema: motion; Owner: postgres
--

CREATE INDEX idx_ori_hnsw_bahn ON motion.traj_embeddings USING hnsw (orientation_embedding motion.vector_cosine_ops) WITH (m='16', ef_construction='64') WHERE ((seg_id)::text = (traj_id)::text);


--
-- Name: idx_ori_hnsw_seg; Type: INDEX; Schema: motion; Owner: postgres
--

CREATE INDEX idx_ori_hnsw_seg ON motion.traj_embeddings USING hnsw (orientation_embedding motion.vector_cosine_ops) WITH (m='16', ef_construction='64') WHERE ((seg_id)::text <> (traj_id)::text);


--
-- Name: idx_pos_hnsw_bahn; Type: INDEX; Schema: motion; Owner: postgres
--

CREATE INDEX idx_pos_hnsw_bahn ON motion.traj_embeddings USING hnsw (position_embedding motion.vector_cosine_ops) WITH (m='16', ef_construction='64') WHERE ((seg_id)::text = (traj_id)::text);


--
-- Name: idx_pos_hnsw_seg; Type: INDEX; Schema: motion; Owner: postgres
--

CREATE INDEX idx_pos_hnsw_seg ON motion.traj_embeddings USING hnsw (position_embedding motion.vector_cosine_ops) WITH (m='16', ef_construction='64') WHERE ((seg_id)::text <> (traj_id)::text);


--
-- Name: idx_traj_accel_act_traj_id_timestamp; Type: INDEX; Schema: motion; Owner: postgres
--

CREATE INDEX idx_traj_accel_act_traj_id_timestamp ON motion.traj_accel_act USING btree (traj_id, "timestamp");


--
-- Name: idx_traj_info_recording_date_traj_id; Type: INDEX; Schema: motion; Owner: postgres
--

CREATE INDEX idx_traj_info_recording_date_traj_id ON motion.traj_info USING btree (recording_date DESC, traj_id);


--
-- Name: idx_traj_info_traj_id; Type: INDEX; Schema: motion; Owner: postgres
--

CREATE INDEX idx_traj_info_traj_id ON motion.traj_info USING btree (traj_id);


--
-- Name: idx_traj_joint_states_traj_id_timestamp; Type: INDEX; Schema: motion; Owner: postgres
--

CREATE INDEX idx_traj_joint_states_traj_id_timestamp ON motion.traj_joint_states USING btree (traj_id, "timestamp");


--
-- Name: idx_traj_pose_act_traj_id_timestamp; Type: INDEX; Schema: motion; Owner: postgres
--

CREATE INDEX idx_traj_pose_act_traj_id_timestamp ON motion.traj_pose_act USING btree (traj_id, "timestamp");


--
-- Name: idx_traj_pose_raw_act_traj_id_timestamp; Type: INDEX; Schema: motion; Owner: postgres
--

CREATE INDEX idx_traj_pose_raw_act_traj_id_timestamp ON motion.traj_pose_act_raw USING btree (traj_id, "timestamp");


--
-- Name: idx_traj_setpoints_traj_id_timestamp; Type: INDEX; Schema: motion; Owner: postgres
--

CREATE INDEX idx_traj_setpoints_traj_id_timestamp ON motion.traj_setpoints USING btree (traj_id, "timestamp");


--
-- Name: idx_vel_hnsw_bahn; Type: INDEX; Schema: motion; Owner: postgres
--

CREATE INDEX idx_vel_hnsw_bahn ON motion.traj_embeddings USING hnsw (velocity_embedding motion.vector_cosine_ops) WITH (m='16', ef_construction='64') WHERE ((seg_id)::text = (traj_id)::text);


--
-- Name: idx_vel_hnsw_seg; Type: INDEX; Schema: motion; Owner: postgres
--

CREATE INDEX idx_vel_hnsw_seg ON motion.traj_embeddings USING hnsw (velocity_embedding motion.vector_cosine_ops) WITH (m='16', ef_construction='64') WHERE ((seg_id)::text <> (traj_id)::text);


--
-- Name: traj_joint_states_seg_id_timestamp_index; Type: INDEX; Schema: motion; Owner: postgres
--

CREATE INDEX traj_joint_states_seg_id_timestamp_index ON motion.traj_joint_states USING btree (seg_id, "timestamp");


--
-- Name: traj_metadata_traj_id_index; Type: INDEX; Schema: motion; Owner: postgres
--

CREATE INDEX traj_metadata_traj_id_index ON motion.traj_metadata USING btree (traj_id);


--
-- Name: traj_orientation_cmd_seg_id_timestamp_index; Type: INDEX; Schema: motion; Owner: postgres
--

CREATE INDEX traj_orientation_cmd_seg_id_timestamp_index ON motion.traj_orientation_cmd USING btree (seg_id, "timestamp");


--
-- Name: traj_pose_act_traj_id_index; Type: INDEX; Schema: motion; Owner: postgres
--

CREATE INDEX traj_pose_act_traj_id_index ON motion.traj_pose_act USING btree (traj_id);


--
-- Name: traj_position_cmd_seg_id_timestamp_index; Type: INDEX; Schema: motion; Owner: postgres
--

CREATE INDEX traj_position_cmd_seg_id_timestamp_index ON motion.traj_position_cmd USING btree (seg_id, "timestamp");


--
-- Name: traj_setpoints_seg_id_timestamp_index; Type: INDEX; Schema: motion; Owner: postgres
--

CREATE INDEX traj_setpoints_seg_id_timestamp_index ON motion.traj_setpoints USING btree (seg_id, "timestamp");


--
-- Name: ed_evaluation fk_ed_eval_traj_info; Type: FK CONSTRAINT; Schema: evaluation; Owner: postgres
--

ALTER TABLE ONLY evaluation.ed_evaluation
    ADD CONSTRAINT fk_ed_eval_traj_info FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: ed_info fk_ed_info_traj_info; Type: FK CONSTRAINT; Schema: evaluation; Owner: postgres
--

ALTER TABLE ONLY evaluation.ed_info
    ADD CONSTRAINT fk_ed_info_traj_info FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: sidtw_evaluation fk_sidtw_evaluation_traj_info; Type: FK CONSTRAINT; Schema: evaluation; Owner: postgres
--

ALTER TABLE ONLY evaluation.sidtw_evaluation
    ADD CONSTRAINT fk_sidtw_evaluation_traj_info FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: sidtw_info fk_sidtw_info_traj_info; Type: FK CONSTRAINT; Schema: evaluation; Owner: postgres
--

ALTER TABLE ONLY evaluation.sidtw_info
    ADD CONSTRAINT fk_sidtw_info_traj_info FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: gd_evaluation gd_evaluation_traj_info_traj_id_fk; Type: FK CONSTRAINT; Schema: evaluation; Owner: postgres
--

ALTER TABLE ONLY evaluation.gd_evaluation
    ADD CONSTRAINT gd_evaluation_traj_info_traj_id_fk FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: gd_info gd_info_traj_info_traj_id_fk; Type: FK CONSTRAINT; Schema: evaluation; Owner: postgres
--

ALTER TABLE ONLY evaluation.gd_info
    ADD CONSTRAINT gd_info_traj_info_traj_id_fk FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: qdtw_evaluation qdtw_evaluation_traj_info_traj_id_fk; Type: FK CONSTRAINT; Schema: evaluation; Owner: postgres
--

ALTER TABLE ONLY evaluation.qdtw_evaluation
    ADD CONSTRAINT qdtw_evaluation_traj_info_traj_id_fk FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: qdtw_info qdtw_info_traj_info_traj_id_fk; Type: FK CONSTRAINT; Schema: evaluation; Owner: postgres
--

ALTER TABLE ONLY evaluation.qdtw_info
    ADD CONSTRAINT qdtw_info_traj_info_traj_id_fk FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: traj_accel_act fk_bahn_accel_ist_bahn_info; Type: FK CONSTRAINT; Schema: motion; Owner: postgres
--

ALTER TABLE ONLY motion.traj_accel_act
    ADD CONSTRAINT fk_bahn_accel_ist_bahn_info FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: traj_position_cmd fk_bahn_position_soll_bahn_info; Type: FK CONSTRAINT; Schema: motion; Owner: postgres
--

ALTER TABLE ONLY motion.traj_position_cmd
    ADD CONSTRAINT fk_bahn_position_soll_bahn_info FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: traj_vel_act fk_bahn_twist_ist_bahn_info; Type: FK CONSTRAINT; Schema: motion; Owner: postgres
--

ALTER TABLE ONLY motion.traj_vel_act
    ADD CONSTRAINT fk_bahn_twist_ist_bahn_info FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: traj_vel_cmd fk_bahn_twist_soll_bahn_info; Type: FK CONSTRAINT; Schema: motion; Owner: postgres
--

ALTER TABLE ONLY motion.traj_vel_cmd
    ADD CONSTRAINT fk_bahn_twist_soll_bahn_info FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: traj_accel_cmd fk_traj_accel_cmd_traj_info; Type: FK CONSTRAINT; Schema: motion; Owner: postgres
--

ALTER TABLE ONLY motion.traj_accel_cmd
    ADD CONSTRAINT fk_traj_accel_cmd_traj_info FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: traj_joint_states fk_traj_joint_states_traj_info; Type: FK CONSTRAINT; Schema: motion; Owner: postgres
--

ALTER TABLE ONLY motion.traj_joint_states
    ADD CONSTRAINT fk_traj_joint_states_traj_info FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: traj_orientation_cmd fk_traj_orientation_cmd_traj_info; Type: FK CONSTRAINT; Schema: motion; Owner: postgres
--

ALTER TABLE ONLY motion.traj_orientation_cmd
    ADD CONSTRAINT fk_traj_orientation_cmd_traj_info FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: traj_pose_act fk_traj_pose_act_traj_info; Type: FK CONSTRAINT; Schema: motion; Owner: postgres
--

ALTER TABLE ONLY motion.traj_pose_act
    ADD CONSTRAINT fk_traj_pose_act_traj_info FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: traj_pose_act_raw fk_traj_pose_act_traj_info; Type: FK CONSTRAINT; Schema: motion; Owner: postgres
--

ALTER TABLE ONLY motion.traj_pose_act_raw
    ADD CONSTRAINT fk_traj_pose_act_traj_info FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: traj_setpoints fk_traj_setpoints_traj_info; Type: FK CONSTRAINT; Schema: motion; Owner: postgres
--

ALTER TABLE ONLY motion.traj_setpoints
    ADD CONSTRAINT fk_traj_setpoints_traj_info FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: traj_embeddings traj_embeddings_traj_info_traj_id_fk; Type: FK CONSTRAINT; Schema: motion; Owner: postgres
--

ALTER TABLE ONLY motion.traj_embeddings
    ADD CONSTRAINT traj_embeddings_traj_info_traj_id_fk FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- Name: traj_metadata traj_metadata_traj_info_traj_id_fk; Type: FK CONSTRAINT; Schema: motion; Owner: postgres
--

ALTER TABLE ONLY motion.traj_metadata
    ADD CONSTRAINT traj_metadata_traj_info_traj_id_fk FOREIGN KEY (traj_id) REFERENCES motion.traj_info(traj_id) ON DELETE CASCADE;


--
-- PostgreSQL database dump complete
--

\unrestrict v0kXG156jrszZaadK7eHBA3Ad2NMgV4FrtJb0auad0ONOT8wGFPwSIeNGBW6xdJ

