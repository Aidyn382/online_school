-- ============================================
-- ТОЛЫҚ SQL КОД - Базаны және барлық кестелерді жасау
-- База атауы: online_school
-- Azure SQL Database үшін
-- ============================================

-- ============================================
-- 1-ШІ ҚАДАМ: Базаны жасау
-- ЕСКЕРТУ: Бұл бөлімді master базасында орындаңыз!
-- ============================================

-- Azure Portal-да "Query editor" ашып, master базасын таңдаңыз
-- Немесе базаны Azure Portal-да жасаңыз, содан кейін 2-ші қадамға өтіңіз

IF NOT EXISTS (SELECT * FROM sys.databases WHERE name = 'online_school')
BEGIN
    CREATE DATABASE [online_school]
    COLLATE SQL_Latin1_General_CP1_CI_AS;
    
    PRINT '✅ База "online_school" сәтті жасалды!';
END
ELSE
BEGIN
    PRINT '⚠️  База "online_school" қазірдің өзінде бар.';
END
GO

-- ============================================
-- 2-ШІ ҚАДАМ: Базаға ауысу және кестелерді жасау
-- ЕСКЕРТУ: Бұл бөлімді online_school базасында орындаңыз!
-- ============================================

USE [online_school];
GO

-- ============================================
-- User кестесі (Админдер мен қызметкерлер)
-- ============================================
CREATE TABLE [dbo].[user] (
    [id] INT IDENTITY(1,1) PRIMARY KEY,
    [email] NVARCHAR(120) NOT NULL UNIQUE,
    [name] NVARCHAR(120) NOT NULL,
    [role] NVARCHAR(32) NOT NULL DEFAULT 'student',
    [password_hash] NVARCHAR(255) NOT NULL
);

CREATE INDEX [IX_user_email] ON [dbo].[user] ([email]);
CREATE INDEX [IX_user_role] ON [dbo].[user] ([role]);
GO

-- ============================================
-- Student кестесі
-- ============================================
CREATE TABLE [dbo].[student] (
    [id] INT IDENTITY(1,1) PRIMARY KEY,
    [full_name] NVARCHAR(120) NOT NULL,
    [phone] NVARCHAR(64) NULL,
    [city] NVARCHAR(64) NULL,
    [notes] NVARCHAR(MAX) NULL,
    [is_deleted] BIT NOT NULL DEFAULT 0
);
GO

-- ============================================
-- Teacher кестесі
-- ============================================
CREATE TABLE [dbo].[teacher] (
    [id] INT IDENTITY(1,1) PRIMARY KEY,
    [full_name] NVARCHAR(120) NOT NULL,
    [specialty] NVARCHAR(120) NULL,
    [phone] NVARCHAR(64) NULL,
    [email] NVARCHAR(120) NULL,
    [bio] NVARCHAR(MAX) NULL,
    [photo_url] NVARCHAR(255) NULL,
    [workplace] NVARCHAR(255) NULL,
    [education] NVARCHAR(MAX) NULL,
    [experience] NVARCHAR(255) NULL,
    [password_hash] NVARCHAR(255) NULL,
    [is_deleted] BIT NOT NULL DEFAULT 0
);
GO

-- ============================================
-- Curator кестесі
-- ============================================
CREATE TABLE [dbo].[curator] (
    [id] INT IDENTITY(1,1) PRIMARY KEY,
    [full_name] NVARCHAR(120) NOT NULL,
    [phone] NVARCHAR(64) NULL,
    [city] NVARCHAR(64) NULL,
    [email] NVARCHAR(120) NULL,
    [password_hash] NVARCHAR(255) NULL,
    [is_deleted] BIT NOT NULL DEFAULT 0
);
GO

-- ============================================
-- Course кестесі
-- ============================================
CREATE TABLE [dbo].[course] (
    [id] INT IDENTITY(1,1) PRIMARY KEY,
    [title] NVARCHAR(120) NOT NULL,
    [description] NVARCHAR(MAX) NULL,
    [level] NVARCHAR(64) NULL,
    [language] NVARCHAR(32) NULL,
    [modality] NVARCHAR(32) NULL,
    [price] FLOAT NOT NULL DEFAULT 0.0,
    [duration_weeks] INT NOT NULL DEFAULT 12,
    [duration_months] INT NOT NULL DEFAULT 1,
    [age_from] INT NOT NULL DEFAULT 10,
    [image_url] NVARCHAR(255) NULL,
    [teacher_id] INT NULL,
    [is_deleted] BIT NOT NULL DEFAULT 0,
    FOREIGN KEY ([teacher_id]) REFERENCES [dbo].[teacher]([id])
);
GO

-- ============================================
-- Teacher-Course байланыс кестесі (many-to-many)
-- ============================================
CREATE TABLE [dbo].[teacher_courses] (
    [teacher_id] INT NOT NULL,
    [course_id] INT NOT NULL,
    PRIMARY KEY ([teacher_id], [course_id]),
    FOREIGN KEY ([teacher_id]) REFERENCES [dbo].[teacher]([id]),
    FOREIGN KEY ([course_id]) REFERENCES [dbo].[course]([id])
);
GO

-- ============================================
-- Group кестесі
-- ============================================
CREATE TABLE [dbo].[group] (
    [id] INT IDENTITY(1,1) PRIMARY KEY,
    [name] NVARCHAR(120) NOT NULL,
    [course_id] INT NOT NULL,
    [teacher_id] INT NULL,
    [schedule] NVARCHAR(200) NULL,
    [max_students] INT NOT NULL DEFAULT 12,
    [current_students] INT NOT NULL DEFAULT 0,
    [lessons_per_week] INT NOT NULL DEFAULT 1,
    [selected_days] NVARCHAR(200) NULL,
    [is_deleted] BIT NOT NULL DEFAULT 0,
    FOREIGN KEY ([course_id]) REFERENCES [dbo].[course]([id]),
    FOREIGN KEY ([teacher_id]) REFERENCES [dbo].[teacher]([id])
);
GO

-- ============================================
-- AbonementType кестесі
-- ============================================
CREATE TABLE [dbo].[abonement_type] (
    [id] INT IDENTITY(1,1) PRIMARY KEY,
    [name] NVARCHAR(120) NOT NULL,
    [lessons_count] INT NOT NULL,
    [price] FLOAT NOT NULL,
    [duration_months] INT NOT NULL DEFAULT 1
);
GO

-- ============================================
-- Enrollment кестесі
-- ============================================
CREATE TABLE [dbo].[enrollment] (
    [id] INT IDENTITY(1,1) PRIMARY KEY,
    [student_name] NVARCHAR(120) NOT NULL,
    [student_email] NVARCHAR(120) NOT NULL,
    [student_phone] NVARCHAR(64) NOT NULL,
    [student_id] INT NULL,
    [course_id] INT NOT NULL,
    [teacher_id] INT NULL,
    [group_id] INT NULL,
    [abonement_type_id] INT NULL,
    [payment_amount] FLOAT NOT NULL,
    [card_number] NVARCHAR(64) NULL,
    [card_holder] NVARCHAR(120) NULL,
    [status] NVARCHAR(32) NOT NULL DEFAULT 'pending',
    [created_at] DATETIME NOT NULL DEFAULT GETUTCDATE(),
    [is_deleted] BIT NOT NULL DEFAULT 0,
    FOREIGN KEY ([student_id]) REFERENCES [dbo].[student]([id]),
    FOREIGN KEY ([course_id]) REFERENCES [dbo].[course]([id]),
    FOREIGN KEY ([teacher_id]) REFERENCES [dbo].[teacher]([id]),
    FOREIGN KEY ([group_id]) REFERENCES [dbo].[group]([id]),
    FOREIGN KEY ([abonement_type_id]) REFERENCES [dbo].[abonement_type]([id])
);

CREATE INDEX [IX_enrollment_status] ON [dbo].[enrollment] ([status]);
CREATE INDEX [IX_enrollment_student_id] ON [dbo].[enrollment] ([student_id]);
GO

-- ============================================
-- Abonement кестесі
-- ============================================
CREATE TABLE [dbo].[abonement] (
    [id] INT IDENTITY(1,1) PRIMARY KEY,
    [student_name] NVARCHAR(120) NOT NULL,
    [course_name] NVARCHAR(120) NOT NULL,
    [lessons_total] INT NOT NULL DEFAULT 48,
    [lessons_left] INT NOT NULL DEFAULT 48,
    [status] NVARCHAR(32) NOT NULL DEFAULT 'active'
);
GO

-- ============================================
-- Report кестесі
-- ============================================
CREATE TABLE [dbo].[report] (
    [id] INT IDENTITY(1,1) PRIMARY KEY,
    [title] NVARCHAR(200) NOT NULL,
    [content] NVARCHAR(MAX) NULL
);
GO

-- ============================================
-- Нәтиже
-- ============================================
PRINT '';
PRINT '============================================';
PRINT '✅ Барлық кестелер сәтті жасалды!';
PRINT '============================================';
PRINT '';
PRINT '📋 Жасалған кестелер:';
PRINT '   1. user (Админдер мен қызметкерлер)';
PRINT '   2. student (Оқушылар)';
PRINT '   3. teacher (Оқытушылар)';
PRINT '   4. curator (Кураторлар)';
PRINT '   5. course (Курстар)';
PRINT '   6. teacher_courses (Байланыс кестесі)';
PRINT '   7. group (Топтар)';
PRINT '   8. abonement_type (Абонемент түрлері)';
PRINT '   9. enrollment (Өтініштер)';
PRINT '   10. abonement (Абонементтер)';
PRINT '   11. report (Отчеттер)';
PRINT '';
PRINT '👤 Келесі қадам:';
PRINT '   Python скрипті арқылы админ қосыңыз:';
PRINT '   python setup_azure.py';
PRINT '';

