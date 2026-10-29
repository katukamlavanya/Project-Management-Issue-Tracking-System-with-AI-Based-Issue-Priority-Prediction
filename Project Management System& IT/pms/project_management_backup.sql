-- MySQL dump 10.13  Distrib 8.0.46, for Win64 (x86_64)
--
-- Host: localhost    Database: project_management
-- ------------------------------------------------------
-- Server version	8.0.46

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `activity_reports`
--

DROP TABLE IF EXISTS `activity_reports`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `activity_reports` (
  `log_id` int NOT NULL AUTO_INCREMENT,
  `issue_id` int DEFAULT NULL,
  `action` varchar(100) NOT NULL,
  `old_status` varchar(30) DEFAULT NULL,
  `new_status` varchar(30) DEFAULT NULL,
  `details` longtext,
  `report_type` varchar(50) DEFAULT NULL,
  `generated_at` datetime(6) NOT NULL,
  `user_id` bigint NOT NULL,
  `project_id` int DEFAULT NULL,
  `task_id` int DEFAULT NULL,
  PRIMARY KEY (`log_id`),
  KEY `activity_reports_user_id_37635a2a_fk_users_id` (`user_id`),
  KEY `activity_reports_project_id_563d1832_fk_projects_project_id` (`project_id`),
  KEY `activity_reports_task_id_37e9358a_fk_tasks_task_id` (`task_id`),
  CONSTRAINT `activity_reports_project_id_563d1832_fk_projects_project_id` FOREIGN KEY (`project_id`) REFERENCES `projects` (`project_id`),
  CONSTRAINT `activity_reports_task_id_37e9358a_fk_tasks_task_id` FOREIGN KEY (`task_id`) REFERENCES `tasks` (`task_id`),
  CONSTRAINT `activity_reports_user_id_37635a2a_fk_users_id` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `activity_reports`
--

LOCK TABLES `activity_reports` WRITE;
/*!40000 ALTER TABLE `activity_reports` DISABLE KEYS */;
INSERT INTO `activity_reports` VALUES (4,NULL,'Saved Task: Create Signup Page and Login Page',NULL,NULL,NULL,NULL,'2026-08-23 09:52:58.842781',8,NULL,3),(5,NULL,'QA Review Completed','In Review','In Progress','Shravika reviewed \"Create Signup Page and Login Page\" and changed the status from \"In Review\" to \"In Progress\".','QA Review','2026-08-23 16:26:14.187158',4,3,3),(6,NULL,'Task Status Updated','In Progress','In Review','Bhavana changed \"Create Signup Page and Login Page\" from \"In Progress\" to \"In Review\".','Task Status','2026-08-23 16:30:13.905285',2,3,3),(7,NULL,'QA Review Completed','In Review','Completed','Shravika reviewed \"Create Signup Page and Login Page\" and changed the status from \"In Review\" to \"Completed\".','QA Review','2026-08-23 16:31:51.593694',4,3,3);
/*!40000 ALTER TABLE `activity_reports` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `auth_group`
--

DROP TABLE IF EXISTS `auth_group`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_group` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(150) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `auth_group`
--

LOCK TABLES `auth_group` WRITE;
/*!40000 ALTER TABLE `auth_group` DISABLE KEYS */;
INSERT INTO `auth_group` VALUES (1,'Project_Manager');
/*!40000 ALTER TABLE `auth_group` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `auth_group_permissions`
--

DROP TABLE IF EXISTS `auth_group_permissions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_group_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `group_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=41 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `auth_group_permissions`
--

LOCK TABLES `auth_group_permissions` WRITE;
/*!40000 ALTER TABLE `auth_group_permissions` DISABLE KEYS */;
INSERT INTO `auth_group_permissions` VALUES (1,1,1),(2,1,2),(3,1,3),(4,1,4),(5,1,5),(6,1,6),(7,1,7),(8,1,8),(9,1,9),(10,1,10),(11,1,11),(12,1,12),(13,1,13),(14,1,14),(15,1,15),(16,1,16),(17,1,17),(18,1,18),(19,1,19),(20,1,20),(21,1,21),(22,1,22),(23,1,23),(24,1,24),(25,1,25),(26,1,26),(27,1,27),(28,1,28),(29,1,29),(30,1,30),(31,1,31),(32,1,32),(33,1,33),(34,1,34),(35,1,35),(36,1,36),(37,1,37),(38,1,38),(39,1,39),(40,1,40);
/*!40000 ALTER TABLE `auth_group_permissions` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `auth_permission`
--

DROP TABLE IF EXISTS `auth_permission`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `auth_permission` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `content_type_id` int NOT NULL,
  `codename` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`),
  CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=41 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `auth_permission`
--

LOCK TABLES `auth_permission` WRITE;
/*!40000 ALTER TABLE `auth_permission` DISABLE KEYS */;
INSERT INTO `auth_permission` VALUES (1,'Can add log entry',1,'add_logentry'),(2,'Can change log entry',1,'change_logentry'),(3,'Can delete log entry',1,'delete_logentry'),(4,'Can view log entry',1,'view_logentry'),(5,'Can add permission',3,'add_permission'),(6,'Can change permission',3,'change_permission'),(7,'Can delete permission',3,'delete_permission'),(8,'Can view permission',3,'view_permission'),(9,'Can add group',2,'add_group'),(10,'Can change group',2,'change_group'),(11,'Can delete group',2,'delete_group'),(12,'Can view group',2,'view_group'),(13,'Can add content type',4,'add_contenttype'),(14,'Can change content type',4,'change_contenttype'),(15,'Can delete content type',4,'delete_contenttype'),(16,'Can view content type',4,'view_contenttype'),(17,'Can add session',5,'add_session'),(18,'Can change session',5,'change_session'),(19,'Can delete session',5,'delete_session'),(20,'Can view session',5,'view_session'),(21,'Can add custom user',8,'add_customuser'),(22,'Can change custom user',8,'change_customuser'),(23,'Can delete custom user',8,'delete_customuser'),(24,'Can view custom user',8,'view_customuser'),(25,'Can add project',9,'add_project'),(26,'Can change project',9,'change_project'),(27,'Can delete project',9,'delete_project'),(28,'Can view project',9,'view_project'),(29,'Can add task',10,'add_task'),(30,'Can change task',10,'change_task'),(31,'Can delete task',10,'delete_task'),(32,'Can view task',10,'view_task'),(33,'Can add comment file',7,'add_commentfile'),(34,'Can change comment file',7,'change_commentfile'),(35,'Can delete comment file',7,'delete_commentfile'),(36,'Can view comment file',7,'view_commentfile'),(37,'Can add activity report',6,'add_activityreport'),(38,'Can change activity report',6,'change_activityreport'),(39,'Can delete activity report',6,'delete_activityreport'),(40,'Can view activity report',6,'view_activityreport');
/*!40000 ALTER TABLE `auth_permission` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `comments_files`
--

DROP TABLE IF EXISTS `comments_files`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `comments_files` (
  `record_id` int NOT NULL AUTO_INCREMENT,
  `comment_text` longtext,
  `file_name` varchar(255) DEFAULT NULL,
  `file_path` varchar(100) DEFAULT NULL,
  `file_type` varchar(50) DEFAULT NULL,
  `is_read` tinyint(1) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `user_id` bigint NOT NULL,
  `project_id` int DEFAULT NULL,
  `task_id` int DEFAULT NULL,
  `attachment_type` varchar(50) DEFAULT NULL,
  `title` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`record_id`),
  KEY `comments_files_user_id_ec17a75d_fk_users_id` (`user_id`),
  KEY `comments_files_project_id_0dfcc91f_fk_projects_project_id` (`project_id`),
  KEY `comments_files_task_id_18d74159_fk_tasks_task_id` (`task_id`),
  CONSTRAINT `comments_files_project_id_0dfcc91f_fk_projects_project_id` FOREIGN KEY (`project_id`) REFERENCES `projects` (`project_id`),
  CONSTRAINT `comments_files_task_id_18d74159_fk_tasks_task_id` FOREIGN KEY (`task_id`) REFERENCES `tasks` (`task_id`),
  CONSTRAINT `comments_files_user_id_ec17a75d_fk_users_id` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=14 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `comments_files`
--

LOCK TABLES `comments_files` WRITE;
/*!40000 ALTER TABLE `comments_files` DISABLE KEYS */;
INSERT INTO `comments_files` VALUES (8,'Scucessfully created the signup and login pages with best layout','login.png','attachments/login_SWCQhVj.png','image/png',0,'2026-08-23 11:37:36.688848',2,NULL,3,NULL,NULL),(9,'Scucessfully created the signup and login pages with best layout','signup.png','attachments/signup.png','image/png',0,'2026-08-23 15:38:41.226932',2,NULL,3,NULL,NULL),(10,'Scucessfully created the signup and login pages with best layout','login page.jpg','attachments/login_page_aGnhmdM.jpg','image/jpeg',0,'2026-08-23 15:48:00.125112',2,NULL,3,NULL,NULL),(11,'Signup and Login pages were tested successfully. Form validation, valid login, invalid login, and page layout are working as expected.',NULL,'',NULL,0,'2026-08-23 16:05:12.588246',4,NULL,3,NULL,NULL),(12,'login page has some error',NULL,'',NULL,0,'2026-08-23 16:26:30.215463',4,NULL,3,NULL,NULL),(13,'updated','login.png','attachments/login_v5Kxpuv.png','image/png',0,'2026-08-23 16:29:58.027474',2,NULL,3,NULL,NULL);
/*!40000 ALTER TABLE `comments_files` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `django_admin_log`
--

DROP TABLE IF EXISTS `django_admin_log`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_admin_log` (
  `id` int NOT NULL AUTO_INCREMENT,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint unsigned NOT NULL,
  `change_message` longtext NOT NULL,
  `content_type_id` int DEFAULT NULL,
  `user_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  KEY `django_admin_log_user_id_c564eba6_fk_users_id` (`user_id`),
  CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  CONSTRAINT `django_admin_log_user_id_c564eba6_fk_users_id` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`),
  CONSTRAINT `django_admin_log_chk_1` CHECK ((`action_flag` >= 0))
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `django_admin_log`
--

LOCK TABLES `django_admin_log` WRITE;
/*!40000 ALTER TABLE `django_admin_log` DISABLE KEYS */;
INSERT INTO `django_admin_log` VALUES (1,'2026-08-20 07:52:17.146411','1','Project_Manager',1,'[{\"added\": {}}]',2,1),(2,'2026-08-20 07:52:23.888718','1','Project_Manager',2,'[]',2,1);
/*!40000 ALTER TABLE `django_admin_log` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `django_content_type`
--

DROP TABLE IF EXISTS `django_content_type`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_content_type` (
  `id` int NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `django_content_type`
--

LOCK TABLES `django_content_type` WRITE;
/*!40000 ALTER TABLE `django_content_type` DISABLE KEYS */;
INSERT INTO `django_content_type` VALUES (1,'admin','logentry'),(2,'auth','group'),(3,'auth','permission'),(4,'contenttypes','contenttype'),(6,'core','activityreport'),(7,'core','commentfile'),(8,'core','customuser'),(9,'core','project'),(10,'core','task'),(5,'sessions','session');
/*!40000 ALTER TABLE `django_content_type` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `django_migrations`
--

DROP TABLE IF EXISTS `django_migrations`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_migrations` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=23 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `django_migrations`
--

LOCK TABLES `django_migrations` WRITE;
/*!40000 ALTER TABLE `django_migrations` DISABLE KEYS */;
INSERT INTO `django_migrations` VALUES (1,'contenttypes','0001_initial','2026-08-20 04:33:56.079385'),(2,'contenttypes','0002_remove_content_type_name','2026-08-20 04:33:56.215905'),(3,'auth','0001_initial','2026-08-20 04:33:56.704121'),(4,'auth','0002_alter_permission_name_max_length','2026-08-20 04:33:56.803631'),(5,'auth','0003_alter_user_email_max_length','2026-08-20 04:33:56.815466'),(6,'auth','0004_alter_user_username_opts','2026-08-20 04:33:56.825991'),(7,'auth','0005_alter_user_last_login_null','2026-08-20 04:33:56.836049'),(8,'auth','0006_require_contenttypes_0002','2026-08-20 04:33:56.841276'),(9,'auth','0007_alter_validators_add_error_messages','2026-08-20 04:33:56.851023'),(10,'auth','0008_alter_user_username_max_length','2026-08-20 04:33:56.862263'),(11,'auth','0009_alter_user_last_name_max_length','2026-08-20 04:33:56.873163'),(12,'auth','0010_alter_group_name_max_length','2026-08-20 04:33:56.896460'),(13,'auth','0011_update_proxy_permissions','2026-08-20 04:33:56.906719'),(14,'auth','0012_alter_user_first_name_max_length','2026-08-20 04:33:56.914336'),(15,'core','0001_initial','2026-08-20 04:33:58.908794'),(16,'admin','0001_initial','2026-08-20 04:33:59.179258'),(17,'admin','0002_logentry_remove_auto_add','2026-08-20 04:33:59.191988'),(18,'admin','0003_logentry_add_action_flag_choices','2026-08-20 04:33:59.213100'),(19,'sessions','0001_initial','2026-08-20 04:33:59.270506'),(20,'core','0002_alter_project_priority_alter_project_status_and_more','2026-08-21 15:07:40.352290'),(21,'core','0002_alter_project_created_by_alter_project_team_members','2026-08-22 12:06:16.914786'),(22,'core','0003_commentfile_attachment_type_commentfile_title_and_more','2026-08-23 10:53:04.589853');
/*!40000 ALTER TABLE `django_migrations` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `django_session`
--

DROP TABLE IF EXISTS `django_session`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL,
  PRIMARY KEY (`session_key`),
  KEY `django_session_expire_date_a5c62663` (`expire_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `django_session`
--

LOCK TABLES `django_session` WRITE;
/*!40000 ALTER TABLE `django_session` DISABLE KEYS */;
INSERT INTO `django_session` VALUES ('johw6b5q929x6t8v7pmliw5838rnm96a','.eJxVjMsOwiAQAP9lz4bwkkKP3vsNZNmlUjWQlPZk_HfTpAe9zkzmDRH3rcS95zUuDCN4uPyyhPTM9RD8wHpvglrd1iWJIxGn7WJqnF-3s_0bFOwFRghkvdVKBc3aGUlSsSVMmYwl1qSS82EmhcOVLIZsvZfGzYMySSOzdPD5AtkLN8M:1wyCMd:pF3riyEe_kgvUmRfemZRy1022yVuSzaWNxLXt3p4EIs','2026-09-06 17:52:11.785432');
/*!40000 ALTER TABLE `django_session` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `projects`
--

DROP TABLE IF EXISTS `projects`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `projects` (
  `project_id` int NOT NULL AUTO_INCREMENT,
  `project_name` varchar(150) NOT NULL,
  `description` longtext NOT NULL,
  `start_date` date NOT NULL,
  `end_date` date NOT NULL,
  `deadline` date NOT NULL,
  `status` varchar(30) NOT NULL,
  `priority` varchar(20) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `created_by` bigint NOT NULL,
  PRIMARY KEY (`project_id`),
  KEY `projects_created_by_a99c4979_fk_users_id` (`created_by`),
  CONSTRAINT `projects_created_by_a99c4979_fk_users_id` FOREIGN KEY (`created_by`) REFERENCES `users` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `projects`
--

LOCK TABLES `projects` WRITE;
/*!40000 ALTER TABLE `projects` DISABLE KEYS */;
INSERT INTO `projects` VALUES (3,'Medicine Door Delivery','Medicine Door Delivery is an online healthcare service that allows customers to order medicines from home and have them delivered directly to their doorstep. Users can search for medicines, upload prescriptions when required, add products to a cart, place orders, and track delivery status. The system helps save time, provides convenient access to medicines, and reduces the need to visit a pharmacy in person. It can also provide features such as secure online payments, order history, delivery notifications, and prescription management.','2026-08-23','2026-09-23','2026-09-22','Planning','Medium','2026-08-23 09:50:11.384678','2026-08-23 09:50:11.384729',8);
/*!40000 ALTER TABLE `projects` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `projects_team_members`
--

DROP TABLE IF EXISTS `projects_team_members`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `projects_team_members` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `project_id` int NOT NULL,
  `customuser_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `projects_team_members_project_id_customuser_id_1f69126b_uniq` (`project_id`,`customuser_id`),
  KEY `projects_team_members_customuser_id_bac3cc47_fk_users_id` (`customuser_id`),
  CONSTRAINT `projects_team_members_customuser_id_bac3cc47_fk_users_id` FOREIGN KEY (`customuser_id`) REFERENCES `users` (`id`),
  CONSTRAINT `projects_team_members_project_id_5ab1ac11_fk_projects_project_id` FOREIGN KEY (`project_id`) REFERENCES `projects` (`project_id`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `projects_team_members`
--

LOCK TABLES `projects_team_members` WRITE;
/*!40000 ALTER TABLE `projects_team_members` DISABLE KEYS */;
INSERT INTO `projects_team_members` VALUES (5,3,2),(6,3,4);
/*!40000 ALTER TABLE `projects_team_members` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `tasks`
--

DROP TABLE IF EXISTS `tasks`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tasks` (
  `task_id` int NOT NULL AUTO_INCREMENT,
  `title` varchar(150) NOT NULL,
  `description` longtext NOT NULL,
  `task_type` varchar(50) NOT NULL,
  `severity` varchar(20) DEFAULT NULL,
  `priority` varchar(20) NOT NULL,
  `status` varchar(30) NOT NULL,
  `due_date` date NOT NULL,
  `completed_at` datetime(6) DEFAULT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `assigned_to` bigint DEFAULT NULL,
  `project_id` int NOT NULL,
  `reported_by` bigint DEFAULT NULL,
  PRIMARY KEY (`task_id`),
  KEY `tasks_assigned_to_4cd0cdcb_fk_users_id` (`assigned_to`),
  KEY `tasks_project_id_288f49d9_fk_projects_project_id` (`project_id`),
  KEY `tasks_reported_by_6e88d60b_fk_users_id` (`reported_by`),
  CONSTRAINT `tasks_assigned_to_4cd0cdcb_fk_users_id` FOREIGN KEY (`assigned_to`) REFERENCES `users` (`id`),
  CONSTRAINT `tasks_project_id_288f49d9_fk_projects_project_id` FOREIGN KEY (`project_id`) REFERENCES `projects` (`project_id`),
  CONSTRAINT `tasks_reported_by_6e88d60b_fk_users_id` FOREIGN KEY (`reported_by`) REFERENCES `users` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `tasks`
--

LOCK TABLES `tasks` WRITE;
/*!40000 ALTER TABLE `tasks` DISABLE KEYS */;
INSERT INTO `tasks` VALUES (3,'Create Signup Page and Login Page','Create the pages in such a way that the pages should be in professional and with best layout.','Task','Medium','Medium','Completed','2026-08-28','2026-08-23 16:31:51.566221','2026-08-23 09:52:58.824086','2026-08-23 16:31:51.566356',2,3,8);
/*!40000 ALTER TABLE `tasks` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `users` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `full_name` varchar(150) DEFAULT NULL,
  `email` varchar(254) NOT NULL,
  `phone` varchar(20) DEFAULT NULL,
  `role` varchar(50) NOT NULL,
  `status` varchar(20) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `email` (`email`),
  UNIQUE KEY `full_name` (`full_name`)
) ENGINE=InnoDB AUTO_INCREMENT=13 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
INSERT INTO `users` VALUES (1,'pbkdf2_sha256$1200000$qsM55EHZAZR9kzz1WOPyQj$Y1gwz/57HzWS2PhxaRDP3IopUnBJlj24ShcL+QUunSw=','2026-08-22 09:55:34.289297',1,NULL,'pallavi@gmail.com',NULL,'Admin','Active',1,1,'2026-08-20 04:34:44.691668','2026-08-20 16:42:30.913791'),(2,'pbkdf2_sha256$1200000$iOEql2ctsE7QyORkCh4qdq$Y7UYOHix/HOLOjL8J3Ut0a0yCbyqBvxlkLHwehfnXO8=','2026-08-23 16:28:55.617109',0,'Bhavana','margambhavana904@gmail.com','9014053709','Developer','Active',0,1,'2026-08-20 04:35:37.640375','2026-08-20 04:35:37.640436'),(4,'pbkdf2_sha256$1200000$rfHn91duM9o1tmdNVF9cMy$Tl+zGorLOtSclOe2CQuxvvKT5cbZy1VadDxIs5dsXIw=','2026-08-23 16:30:45.028374',0,'Shravika','shravika@gmail.com','67893456780','Tester','Active',0,1,'2026-08-20 05:09:44.354556','2026-08-20 05:09:44.354585'),(5,'pbkdf2_sha256$1200000$KiF2q1hICAALot9qPI0nG9$ZnrhyAlFkrh2GwE7KXci90wh5wwiEZmaumBZY7Krnq4=','2026-08-20 18:46:14.992677',0,'Nithya','nithya@gmail.com','8096338439','Client','Active',0,1,'2026-08-20 05:27:35.837800','2026-08-20 05:27:35.837850'),(6,'pbkdf2_sha256$1200000$72e1g816ux11K62xaUhHCH$vuyt1sB9123YyoMohMd4jkBdIRHYIPF2NsahZ+44O6w=',NULL,0,'Manohar','manohar@gmail.com','9849504865','Project Manager','Active',0,1,'2026-08-20 05:59:20.445105','2026-08-20 05:59:20.445163'),(7,'pbkdf2_sha256$1200000$iw4N4wEfc1Dj0QdW0ucGAa$4PJQNZyEcvsjy4L/FGXRm1Q0aSTjdn4nc2BoUyT+BN8=','2026-08-20 06:07:09.918389',0,'Shobha','shobha@gmail.com','9849504864','Developer','Active',0,1,'2026-08-20 06:04:07.619796','2026-08-20 06:04:07.619852'),(8,'pbkdf2_sha256$1200000$rA3a6dX5lqalPgl03v6LR7$7GKMxRcM2/YyOjk3LS26BzR6beHJiaWKdcR7kLKpdvA=','2026-08-23 17:52:11.774332',0,'Lavanya','lavanya@gmail.com','94456795678','Project Manager','Active',0,1,'2026-08-20 06:08:14.339297','2026-08-22 09:57:04.384795'),(9,'pbkdf2_sha256$1200000$4zs2h7kSoitSkfMvZncbfq$DZIcZm1I7MSiHYloOAjJ+CSrw7WC1wNOUgxhGxWFeQg=','2026-08-20 06:15:04.720273',0,'Margam','margam@gmail.com','9742478896','Tester','Active',0,1,'2026-08-20 06:14:50.302277','2026-08-20 06:14:50.302325'),(10,'pbkdf2_sha256$1200000$N764VQ0cYfLkHQkknXFAMs$O976x7kgnYl2sKxEIXHoV0W1faxR+GgyQVTQ/cvkv5g=','2026-08-20 06:33:45.858603',0,'Akhila','akhila@gmail.com','90045783578','Tester','Inactive',0,1,'2026-08-20 06:33:30.423060','2026-08-21 17:07:25.296697'),(11,'pbkdf2_sha256$1200000$cEdoP32vEqWHjSEp1YVwX3$QD4RcINyzYdAj/IbjGDcL2B2Vkr4mXb9SqJXLc3tsdM=','2026-08-20 16:09:16.188116',0,'Bhanu','bhanu@gmail.com','9550188807','Client','Active',0,1,'2026-08-20 16:08:38.354087','2026-08-20 16:08:38.354150'),(12,'pbkdf2_sha256$1200000$mfXYWB6QJ0jvO2u8o9ymFW$FUYMQB1TY1igFe2UA2zyybarAj+wEfmbNZMJf5M0zvA=','2026-08-21 12:35:06.474686',0,'Manisha Gaddam','manisha@gmail.com','9745645677','Tester','Active',0,1,'2026-08-21 09:06:57.111822','2026-08-21 09:07:41.652814');
/*!40000 ALTER TABLE `users` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `users_groups`
--

DROP TABLE IF EXISTS `users_groups`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `users_groups` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `customuser_id` bigint NOT NULL,
  `group_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `users_groups_customuser_id_group_id_927de924_uniq` (`customuser_id`,`group_id`),
  KEY `users_groups_group_id_2f3517aa_fk_auth_group_id` (`group_id`),
  CONSTRAINT `users_groups_customuser_id_4bd991a9_fk_users_id` FOREIGN KEY (`customuser_id`) REFERENCES `users` (`id`),
  CONSTRAINT `users_groups_group_id_2f3517aa_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users_groups`
--

LOCK TABLES `users_groups` WRITE;
/*!40000 ALTER TABLE `users_groups` DISABLE KEYS */;
/*!40000 ALTER TABLE `users_groups` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `users_user_permissions`
--

DROP TABLE IF EXISTS `users_user_permissions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `users_user_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `customuser_id` bigint NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `users_user_permissions_customuser_id_permission_id_2b4e4e39_uniq` (`customuser_id`,`permission_id`),
  KEY `users_user_permissio_permission_id_6d08dcd2_fk_auth_perm` (`permission_id`),
  CONSTRAINT `users_user_permissio_permission_id_6d08dcd2_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  CONSTRAINT `users_user_permissions_customuser_id_efdb305c_fk_users_id` FOREIGN KEY (`customuser_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users_user_permissions`
--

LOCK TABLES `users_user_permissions` WRITE;
/*!40000 ALTER TABLE `users_user_permissions` DISABLE KEYS */;
/*!40000 ALTER TABLE `users_user_permissions` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-08-24 12:17:22
