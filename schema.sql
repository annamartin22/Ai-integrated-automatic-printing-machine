-- AI-Based Intelligent Automatic Printing Machine
-- MySQL Database Schema

CREATE DATABASE IF NOT EXISTS `ai_printing_machine`
  DEFAULT CHARACTER SET utf8mb4
  DEFAULT COLLATE utf8mb4_unicode_ci;

USE `ai_printing_machine`;

-- 1. Temporary Access Sessions Table
CREATE TABLE IF NOT EXISTS `access_sessions` (
  `id` INT AUTO_INCREMENT PRIMARY KEY,
  `session_token` VARCHAR(64) NOT NULL UNIQUE,
  `status` VARCHAR(32) NOT NULL DEFAULT 'CREATED',
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `expires_at` DATETIME NOT NULL,
  `client_ip` VARCHAR(45) NULL,
  `user_agent` VARCHAR(255) NULL,
  INDEX `idx_session_token` (`session_token`),
  INDEX `idx_session_status` (`status`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 2. Print Jobs Table
CREATE TABLE IF NOT EXISTS `print_jobs` (
  `id` INT AUTO_INCREMENT PRIMARY KEY,
  `job_reference` VARCHAR(32) NOT NULL UNIQUE,
  `session_id` INT NOT NULL,
  `original_filename` VARCHAR(255) NOT NULL,
  `stored_filename` VARCHAR(255) NOT NULL,
  `file_path` VARCHAR(512) NOT NULL,
  `file_type` VARCHAR(16) NOT NULL,
  `file_size_bytes` INT NOT NULL,

  -- AI Document Analysis Columns
  `page_count` INT NOT NULL DEFAULT 1,
  `page_width_mm` FLOAT DEFAULT 210.0,
  `page_height_mm` FLOAT DEFAULT 297.0,
  `orientation` VARCHAR(16) DEFAULT 'Portrait',
  `color_pages_count` INT DEFAULT 0,
  `bw_pages_count` INT DEFAULT 1,
  `blank_pages_json` TEXT NULL,
  `blur_score` FLOAT DEFAULT 0.0,
  `quality_rating` VARCHAR(32) DEFAULT 'Good',
  `skew_angle` FLOAT DEFAULT 0.0,
  `sensitive_data_json` TEXT NULL,
  `analysis_summary` TEXT NULL,

  -- Print Configuration Settings
  `copies` INT NOT NULL DEFAULT 1,
  `page_range` VARCHAR(64) NOT NULL DEFAULT 'all',
  `pages_to_print_count` INT NOT NULL DEFAULT 1,
  `color_mode` VARCHAR(16) NOT NULL DEFAULT 'bw',
  `duplex_mode` VARCHAR(16) NOT NULL DEFAULT 'simplex',
  `paper_size` VARCHAR(16) NOT NULL DEFAULT 'A4',

  -- Dynamic Cost
  `base_cost` FLOAT NOT NULL DEFAULT 0.0,
  `duplex_discount` FLOAT NOT NULL DEFAULT 0.0,
  `total_cost` FLOAT NOT NULL DEFAULT 0.0,
  `currency` VARCHAR(8) NOT NULL DEFAULT 'INR',

  -- Progress and Status
  `status` VARCHAR(32) NOT NULL DEFAULT 'UPLOADED',
  `progress_percent` INT NOT NULL DEFAULT 0,
  `current_printing_page` INT DEFAULT 0,
  `printer_used` VARCHAR(128) DEFAULT 'Demo Printer',
  `error_message` TEXT NULL,
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  `printed_at` DATETIME NULL,

  INDEX `idx_job_reference` (`job_reference`),
  INDEX `idx_job_session` (`session_id`),
  INDEX `idx_job_status` (`status`),
  CONSTRAINT `fk_job_session` FOREIGN KEY (`session_id`) REFERENCES `access_sessions` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 3. Payment Transactions Table
CREATE TABLE IF NOT EXISTS `payment_transactions` (
  `id` INT AUTO_INCREMENT PRIMARY KEY,
  `job_id` INT NOT NULL,
  `transaction_reference` VARCHAR(64) NOT NULL UNIQUE,
  `order_id` VARCHAR(64) NULL,
  `payment_mode` VARCHAR(16) NOT NULL DEFAULT 'demo',
  `amount` FLOAT NOT NULL,
  `currency` VARCHAR(8) NOT NULL DEFAULT 'INR',
  `status` VARCHAR(24) NOT NULL DEFAULT 'PENDING',
  `provider_response_json` TEXT NULL,
  `verified_at` DATETIME NULL,
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

  INDEX `idx_payment_ref` (`transaction_reference`),
  INDEX `idx_payment_job` (`job_id`),
  INDEX `idx_payment_status` (`status`),
  CONSTRAINT `fk_payment_job` FOREIGN KEY (`job_id`) REFERENCES `print_jobs` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 4. Pricing Configuration Table
CREATE TABLE IF NOT EXISTS `pricing_configs` (
  `id` INT AUTO_INCREMENT PRIMARY KEY,
  `bw_price_per_page` FLOAT NOT NULL DEFAULT 2.00,
  `color_price_per_page` FLOAT NOT NULL DEFAULT 10.00,
  `duplex_discount_percent` FLOAT NOT NULL DEFAULT 10.0,
  `min_charge` FLOAT NOT NULL DEFAULT 2.00,
  `updated_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  `updated_by` VARCHAR(64) DEFAULT 'system'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 5. Administrator Accounts Table
CREATE TABLE IF NOT EXISTS `admin_users` (
  `id` INT AUTO_INCREMENT PRIMARY KEY,
  `username` VARCHAR(64) NOT NULL UNIQUE,
  `password_hash` VARCHAR(255) NOT NULL,
  `role` VARCHAR(32) NOT NULL DEFAULT 'admin',
  `created_at` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `last_login` DATETIME NULL,
  INDEX `idx_admin_username` (`username`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 6. System Audit Logs Table
CREATE TABLE IF NOT EXISTS `system_logs` (
  `id` INT AUTO_INCREMENT PRIMARY KEY,
  `level` VARCHAR(16) NOT NULL DEFAULT 'INFO',
  `module` VARCHAR(32) NOT NULL DEFAULT 'SYSTEM',
  `message` TEXT NOT NULL,
  `job_reference` VARCHAR(32) NULL,
  `session_token` VARCHAR(64) NULL,
  `ip_address` VARCHAR(45) NULL,
  `timestamp` DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  INDEX `idx_log_level` (`level`),
  INDEX `idx_log_module` (`module`),
  INDEX `idx_log_time` (`timestamp`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Insert initial pricing if empty
INSERT INTO `pricing_configs` (`id`, `bw_price_per_page`, `color_price_per_page`, `duplex_discount_percent`, `min_charge`, `updated_by`)
SELECT 1, 2.00, 10.00, 10.0, 2.00, 'schema_init'
WHERE NOT EXISTS (SELECT 1 FROM `pricing_configs` WHERE id = 1);
