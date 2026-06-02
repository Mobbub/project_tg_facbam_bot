-- MySQL dump 10.13  Distrib 8.0.42, for Win64 (x86_64)
--
-- Host: localhost    Database: facbam
-- ------------------------------------------------------
-- Server version	8.0.42

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `analytics_events`
--

DROP TABLE IF EXISTS `analytics_events`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `analytics_events` (
  `id` int NOT NULL AUTO_INCREMENT,
  `chat_id` int DEFAULT NULL,
  `username` varchar(255) DEFAULT NULL,
  `event_type` varchar(50) DEFAULT NULL,
  `event_name` varchar(255) DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=24 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `analytics_events`
--

LOCK TABLES `analytics_events` WRITE;
/*!40000 ALTER TABLE `analytics_events` DISABLE KEYS */;
INSERT INTO `analytics_events` VALUES (1,2028618091,'provodTech','message','/start','2026-05-30 12:02:34'),(2,2028618091,'provodTech','message','/start','2026-05-30 12:02:49'),(3,2028618091,'provodTech','message','/start','2026-05-30 12:03:47'),(4,2028618091,'provodTech','message','Найти игрока','2026-05-30 12:04:19'),(5,2028618091,'provodTech','message','/start','2026-05-30 12:05:22'),(6,2028618091,'provodTech','message','Скролл игроков','2026-05-30 12:06:01'),(7,2028618091,'provodTech','button','evaluate','2026-05-30 12:06:06'),(8,2028618091,'provodTech','button','rating_10','2026-05-30 12:06:07'),(9,2028618091,'provodTech','button','comments','2026-05-30 12:06:44'),(10,2028618091,'provodTech','button','add_comment','2026-05-30 12:06:45'),(11,2028618091,'provodTech','button','comments','2026-05-30 12:06:54'),(12,2028618091,'provodTech','message','/start','2026-05-30 19:34:01'),(13,2028618091,'provodTech','message','Найти игрока','2026-05-30 19:34:36'),(14,2028618091,'provodTech','message','Найти игрока','2026-05-30 19:35:32'),(15,2028618091,'provodTech','message','Скролл игроков','2026-05-30 19:35:38'),(16,2028618091,'provodTech','message','Найти игрока','2026-05-30 19:38:00'),(17,2028618091,'provodTech','message','Найти игрока','2026-05-30 19:38:36'),(18,2028618091,'provodTech','message','Найти игрока','2026-05-30 19:39:50'),(19,2028618091,'provodTech','message','Найти игрока','2026-05-30 19:40:32'),(20,2028618091,'provodTech','message','/start','2026-05-30 19:41:47'),(21,2028618091,'provodTech','message','Найти игрока','2026-05-30 19:41:53'),(22,2108405240,'skeb0b666','message','Найти игрока','2026-05-30 21:14:37'),(23,2108405240,'skeb0b666','message','Найти игрока','2026-05-30 23:03:57');
/*!40000 ALTER TABLE `analytics_events` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `comments`
--

DROP TABLE IF EXISTS `comments`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `comments` (
  `id_comment` int NOT NULL AUTO_INCREMENT,
  `text_comment` varchar(501) DEFAULT NULL,
  `player_id` varchar(255) DEFAULT NULL,
  `chat_id` int DEFAULT NULL,
  PRIMARY KEY (`id_comment`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `comments`
--

LOCK TABLES `comments` WRITE;
/*!40000 ALTER TABLE `comments` DISABLE KEYS */;
INSERT INTO `comments` VALUES (1,'ikguy','83524ee7-e176-4265-99db-b1815ebdfbab',2028618091);
/*!40000 ALTER TABLE `comments` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `evaluate`
--

DROP TABLE IF EXISTS `evaluate`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `evaluate` (
  `id_evaluate` int NOT NULL AUTO_INCREMENT,
  `evaluate` int DEFAULT NULL,
  `player_id` varchar(255) DEFAULT NULL,
  `chat_id` int DEFAULT NULL,
  PRIMARY KEY (`id_evaluate`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `evaluate`
--

LOCK TABLES `evaluate` WRITE;
/*!40000 ALTER TABLE `evaluate` DISABLE KEYS */;
INSERT INTO `evaluate` VALUES (1,10,'83524ee7-e176-4265-99db-b1815ebdfbab',2028618091);
/*!40000 ALTER TABLE `evaluate` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `players`
--

DROP TABLE IF EXISTS `players`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `players` (
  `player_id` varchar(255) NOT NULL,
  `nickname` varchar(255) DEFAULT NULL,
  `rank_facbam` varchar(255) DEFAULT NULL,
  `change_rank` int DEFAULT NULL,
  `last_match` varchar(255) DEFAULT NULL,
  `rating` decimal(5,2) DEFAULT NULL,
  `count_rating` int DEFAULT NULL,
  `cout_comments` int DEFAULT NULL,
  `avatar` varchar(255) DEFAULT NULL,
  `elo` int DEFAULT NULL,
  `avg_kills` int DEFAULT NULL,
  `avg_deaths` int DEFAULT NULL,
  `avg_assists` int DEFAULT NULL,
  `kd` decimal(5,2) DEFAULT NULL,
  `kr` decimal(5,2) DEFAULT NULL,
  `adr` decimal(5,2) DEFAULT NULL,
  `hs` int DEFAULT NULL,
  `elo_max` int DEFAULT NULL,
  `total_matches` int DEFAULT NULL,
  PRIMARY KEY (`player_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `players`
--

LOCK TABLES `players` WRITE;
/*!40000 ALTER TABLE `players` DISABLE KEYS */;
INSERT INTO `players` VALUES ('83524ee7-e176-4265-99db-b1815ebdfbab','ebalvrotsdvg','бог',0,'1-2d095906-d350-45e3-b7f3-e95edad4836f',10.00,1,1,'https://distribution.faceit-cdn.net/images/2abd13a7-d4e9-49f1-9751-483ebef8b27f.jpg',2143,14,16,5,0.95,0.68,76.59,53,2292,2111),('b8f03648-a65e-442f-ab6e-89b203eeeb1a','kaban_vadim','ЗИБЕРТ1715 В ПРАЙМЕ',1,'1-893d626a-4a38-468d-ac1b-ff0df47dad94',0.00,0,0,'https://distribution.faceit-cdn.net/images/7db515c7-8f5b-4e82-af22-39832dba4614.jpeg',2143,13,15,4,0.96,0.62,67.09,45,2533,657),('c848401a-b4b1-4104-ba04-4370c1dd9657','kikimora__','НЕЧЕМ ГОРДИТЬСЯ',1,'1-05f13765-3082-45ae-99b5-26095b06e745',0.00,0,0,'https://distribution.faceit-cdn.net/images/400d51b1-4651-4371-ba9d-db68649fb913.jpeg',2446,16,16,6,1.06,0.71,78.65,52,2759,1789),('c8881399-1d55-48bd-80f4-7a591137955a','EbalMamuSDVG','безмамное чмо',0,'1-5e6ecba8-6180-4972-be4a-9ee8495e8a47',0.00,0,0,'https://distribution.faceit-cdn.net/images/cfb1b2d7-0941-4c1f-9edb-fd8fdb6fd2b1.jpg',2271,16,15,4,1.09,0.73,78.37,55,2594,2416),('e5e8e2a6-d716-4493-b949-e16965f41654','donk666','НЕФОРМАТ',1,'1-c72f266e-7f3e-4420-bec5-d0b4dbb90b11',0.00,0,0,'https://distribution.faceit-cdn.net/images/2dd1c207-25f0-4fe8-9f60-86d5f4381c02.jpg',4602,23,15,6,1.62,1.10,112.47,65,5360,7089),('fb945110-f48f-4690-9b24-9dd9b59bede5','donk','НПС',1,'1-2297b6d9-269a-4ff9-9064-b5a7e0367f6d',0.00,0,0,'https://distribution.faceit-cdn.net/images/2a37022b-a28c-4cd8-8a2a-c5ab06e0544a.gif',2971,16,16,5,1.08,0.74,81.48,60,3690,4131);
/*!40000 ALTER TABLE `players` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `users_facbam_bot`
--

DROP TABLE IF EXISTS `users_facbam_bot`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `users_facbam_bot` (
  `chat_id` int NOT NULL AUTO_INCREMENT,
  `username` varchar(255) DEFAULT NULL,
  `first_name` varchar(255) DEFAULT NULL,
  `last_name` varchar(255) DEFAULT NULL,
  `phone_number` varchar(50) DEFAULT NULL,
  `player_id` varchar(255) DEFAULT NULL,
  `faceit_profile` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`chat_id`)
) ENGINE=InnoDB AUTO_INCREMENT=2108405241 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users_facbam_bot`
--

LOCK TABLES `users_facbam_bot` WRITE;
/*!40000 ALTER TABLE `users_facbam_bot` DISABLE KEYS */;
INSERT INTO `users_facbam_bot` VALUES (2028618091,NULL,NULL,NULL,NULL,'e5e8e2a6-d716-4493-b949-e16965f41654',NULL),(2108405240,NULL,NULL,NULL,NULL,'b8f03648-a65e-442f-ab6e-89b203eeeb1a',NULL);
/*!40000 ALTER TABLE `users_facbam_bot` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-06-02 16:24:56
