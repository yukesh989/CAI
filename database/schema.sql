-- =====================================================================
-- CareerPath AI - Normalized MySQL Database Schema (MySQL 8.0+)
-- =====================================================================

CREATE DATABASE IF NOT EXISTS careerpath_ai
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE careerpath_ai;

SET FOREIGN_KEY_CHECKS = 0;

DROP TABLE IF EXISTS recently_viewed_careers;
DROP TABLE IF EXISTS password_reset_tokens;
DROP TABLE IF EXISTS chat_history;
DROP TABLE IF EXISTS saved_careers;
DROP TABLE IF EXISTS roadmap_progress;
DROP TABLE IF EXISTS roadmaps;
DROP TABLE IF EXISTS career_courses;
DROP TABLE IF EXISTS courses;
DROP TABLE IF EXISTS recommendations;
DROP TABLE IF EXISTS career_skills;
DROP TABLE IF EXISTS careers;
DROP TABLE IF EXISTS assessment_answers;
DROP TABLE IF EXISTS assessment_questions;
DROP TABLE IF EXISTS student_interests;
DROP TABLE IF EXISTS interests;
DROP TABLE IF EXISTS student_skills;
DROP TABLE IF EXISTS skills;
DROP TABLE IF EXISTS student_profiles;
DROP TABLE IF EXISTS users;

SET FOREIGN_KEY_CHECKS = 1;

-- 1. Users
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(120) NOT NULL,
    email VARCHAR(191) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('student', 'admin') NOT NULL DEFAULT 'student',
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_users_role (role)
) ENGINE=InnoDB;

-- 2. Password Reset Tokens
CREATE TABLE password_reset_tokens (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    token VARCHAR(255) NOT NULL UNIQUE,
    expires_at DATETIME NOT NULL,
    used BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    INDEX idx_reset_token (token)
) ENGINE=InnoDB;

-- 3. Student Profiles
CREATE TABLE student_profiles (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL UNIQUE,
    age INT NULL,
    location VARCHAR(150) NULL,
    education_level VARCHAR(100) NULL,
    degree VARCHAR(120) NULL,
    department VARCHAR(120) NULL,
    college_name VARCHAR(200) NULL,
    cgpa DECIMAL(5,2) NULL,
    cgpa_scale VARCHAR(20) NOT NULL DEFAULT '10.0',
    favourite_subjects TEXT NULL,
    programming_languages TEXT NULL,
    communication_level INT NOT NULL DEFAULT 3,
    leadership_level INT NOT NULL DEFAULT 3,
    problem_solving_level INT NOT NULL DEFAULT 3,
    analytical_level INT NOT NULL DEFAULT 3,
    preferred_job_role VARCHAR(150) NULL,
    expected_salary INT NULL,
    preferred_work_environment VARCHAR(100) NULL,
    career_goals TEXT NULL,
    assessment_completed BOOLEAN NOT NULL DEFAULT FALSE,
    assessment_summary JSON NULL,
    profile_completion INT NOT NULL DEFAULT 0,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- 4. Skills Catalog
CREATE TABLE skills (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    category ENUM('technical', 'programming', 'soft', 'tool', 'domain') NOT NULL DEFAULT 'technical',
    INDEX idx_skills_category (category)
) ENGINE=InnoDB;

-- 5. Student Skills (Junction)
CREATE TABLE student_skills (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    skill_id INT NOT NULL,
    proficiency INT NOT NULL DEFAULT 3 COMMENT '1=Beginner to 5=Expert',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY uq_user_skill (user_id, skill_id),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (skill_id) REFERENCES skills(id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- 6. Interests Catalog
CREATE TABLE interests (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    description VARCHAR(255) NULL
) ENGINE=InnoDB;

-- 7. Student Interests (Junction)
CREATE TABLE student_interests (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    interest_id INT NOT NULL,
    intensity INT NOT NULL DEFAULT 4 COMMENT '1 to 5',
    UNIQUE KEY uq_user_interest (user_id, interest_id),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (interest_id) REFERENCES interests(id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- 8. Assessment Questions
CREATE TABLE assessment_questions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    question_text TEXT NOT NULL,
    dimension VARCHAR(60) NOT NULL,
    options_json JSON NOT NULL COMMENT 'Array of {label, value, scores}',
    display_order INT NOT NULL DEFAULT 0,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    INDEX idx_aq_dimension (dimension),
    INDEX idx_aq_order (display_order)
) ENGINE=InnoDB;

-- 9. Assessment Answers
CREATE TABLE assessment_answers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    question_id INT NOT NULL,
    selected_option VARCHAR(10) NOT NULL,
    score_value DECIMAL(5,2) NOT NULL DEFAULT 0,
    submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY uq_user_question (user_id, question_id),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (question_id) REFERENCES assessment_questions(id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- 10. Careers
CREATE TABLE careers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(120) NOT NULL UNIQUE,
    slug VARCHAR(140) NOT NULL UNIQUE,
    category VARCHAR(80) NOT NULL,
    short_description VARCHAR(300) NOT NULL,
    description TEXT NOT NULL,
    education_requirements VARCHAR(255) NOT NULL,
    preferred_degrees JSON NULL,
    salary_min INT NOT NULL,
    salary_max INT NOT NULL,
    salary_currency VARCHAR(10) NOT NULL DEFAULT 'USD',
    growth_outlook VARCHAR(60) NOT NULL,
    growth_description TEXT NOT NULL,
    responsibilities JSON NOT NULL,
    interest_tags JSON NOT NULL,
    trait_profile JSON NOT NULL,
    work_environments JSON NOT NULL,
    demand_score INT NOT NULL DEFAULT 85,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_careers_category (category)
) ENGINE=InnoDB;

-- 11. Career Required Skills (Junction)
CREATE TABLE career_skills (
    id INT AUTO_INCREMENT PRIMARY KEY,
    career_id INT NOT NULL,
    skill_id INT NOT NULL,
    importance DECIMAL(3,2) NOT NULL DEFAULT 0.80,
    required_level INT NOT NULL DEFAULT 3,
    is_core BOOLEAN NOT NULL DEFAULT TRUE,
    UNIQUE KEY uq_career_skill (career_id, skill_id),
    FOREIGN KEY (career_id) REFERENCES careers(id) ON DELETE CASCADE,
    FOREIGN KEY (skill_id) REFERENCES skills(id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- 12. Recommendations
CREATE TABLE recommendations (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    career_id INT NOT NULL,
    rank_position INT NOT NULL,
    match_score DECIMAL(5,2) NOT NULL,
    skills_score DECIMAL(5,2) NOT NULL,
    interests_score DECIMAL(5,2) NOT NULL,
    education_score DECIMAL(5,2) NOT NULL,
    assessment_score DECIMAL(5,2) NOT NULL,
    preferences_score DECIMAL(5,2) NOT NULL,
    matched_skills JSON NULL,
    missing_skills JSON NULL,
    explanation TEXT NULL,
    generated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (career_id) REFERENCES careers(id) ON DELETE CASCADE,
    INDEX idx_rec_user (user_id)
) ENGINE=InnoDB;

-- 13. Courses
CREATE TABLE courses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    platform VARCHAR(100) NOT NULL,
    description TEXT NOT NULL,
    difficulty ENUM('Beginner', 'Intermediate', 'Advanced') NOT NULL DEFAULT 'Beginner',
    duration VARCHAR(60) NOT NULL,
    url VARCHAR(500) NOT NULL,
    skill_tags JSON NULL,
    is_free BOOLEAN NOT NULL DEFAULT FALSE,
    rating DECIMAL(3,2) NOT NULL DEFAULT 4.70,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- 14. Career Courses (Junction)
CREATE TABLE career_courses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    career_id INT NOT NULL,
    course_id INT NOT NULL,
    UNIQUE KEY uq_career_course (career_id, course_id),
    FOREIGN KEY (career_id) REFERENCES careers(id) ON DELETE CASCADE,
    FOREIGN KEY (course_id) REFERENCES courses(id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- 15. Roadmaps
CREATE TABLE roadmaps (
    id INT AUTO_INCREMENT PRIMARY KEY,
    career_id INT NOT NULL,
    step_number INT NOT NULL,
    title VARCHAR(180) NOT NULL,
    description TEXT NOT NULL,
    estimated_duration VARCHAR(60) NOT NULL,
    resources_json JSON NULL,
    phase VARCHAR(60) NOT NULL DEFAULT 'Foundation',
    UNIQUE KEY uq_career_step (career_id, step_number),
    FOREIGN KEY (career_id) REFERENCES careers(id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- 16. Roadmap Progress
CREATE TABLE roadmap_progress (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    roadmap_id INT NOT NULL,
    completed BOOLEAN NOT NULL DEFAULT FALSE,
    completed_at DATETIME NULL,
    notes VARCHAR(500) NULL,
    UNIQUE KEY uq_user_roadmap (user_id, roadmap_id),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (roadmap_id) REFERENCES roadmaps(id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- 17. Saved Careers
CREATE TABLE saved_careers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    career_id INT NOT NULL,
    saved_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY uq_user_saved_career (user_id, career_id),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (career_id) REFERENCES careers(id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- 18. Recently Viewed Careers
CREATE TABLE recently_viewed_careers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    career_id INT NOT NULL,
    viewed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE KEY uq_user_viewed_career (user_id, career_id),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (career_id) REFERENCES careers(id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- 19. Chat History
CREATE TABLE chat_history (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    role ENUM('user', 'assistant') NOT NULL,
    message TEXT NOT NULL,
    provider VARCHAR(50) NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    INDEX idx_chat_user (user_id)
) ENGINE=InnoDB;
