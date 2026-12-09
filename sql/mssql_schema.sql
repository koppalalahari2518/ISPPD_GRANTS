-- MSSQL Production Schema for ISPPD Grants Module
-- Run this on your ISPPD MSSQL database (or let SQLAlchemy Base.metadata.create_all() create them).
-- Note: In production, `member_id` / `isppd_reg_no` references your existing live ISPPD Members table.

CREATE TABLE dbo.grant_applications (
    id INT IDENTITY(1,1) PRIMARY KEY,
    application_number NVARCHAR(64) NOT NULL UNIQUE,
    member_id INT NOT NULL,
    isppd_reg_no NVARCHAR(64) NOT NULL,
    membership_type NVARCHAR(20) NOT NULL, -- 'LIFE' | 'STUDENT'
    grant_type NVARCHAR(32) NOT NULL,      -- 'TRAVEL_LIFE' | 'RESEARCH_LIFE' | 'RESEARCH_STUDENT'
    cycle_year NVARCHAR(16) NOT NULL DEFAULT '2026-27',
    status NVARCHAR(24) NOT NULL DEFAULT 'DRAFT', -- 'DRAFT' | 'SUBMITTED'

    part1_json NVARCHAR(MAX) NOT NULL DEFAULT '{}',
    part2_json NVARCHAR(MAX) NOT NULL DEFAULT '{}',
    part3_json NVARCHAR(MAX) NOT NULL DEFAULT '{}',
    timeline_json NVARCHAR(MAX) NOT NULL DEFAULT '[]',

    declaration_accepted BIT NOT NULL DEFAULT 0,
    declaration_place NVARCHAR(120) NULL,
    declaration_date DATE NULL,
    pi_signature_name NVARCHAR(200) NULL,
    copi_place NVARCHAR(120) NULL,
    copi_date DATE NULL,
    copi_signature_name NVARCHAR(200) NULL,

    countersign_name NVARCHAR(200) NULL,
    countersign_designation NVARCHAR(200) NULL,
    countersign_address NVARCHAR(MAX) NULL,
    countersign_isppd_no NVARCHAR(64) NULL,
    countersign_mobile NVARCHAR(40) NULL,
    countersign_email NVARCHAR(200) NULL,

    folder1_pdf_path NVARCHAR(500) NULL,
    folder2_pdf_path NVARCHAR(500) NULL,

    submitted_at DATETIME2 NULL,
    created_at DATETIME2 NOT NULL DEFAULT SYSUTCDATETIME(),
    updated_at DATETIME2 NOT NULL DEFAULT SYSUTCDATETIME()
);

CREATE INDEX IX_grant_applications_member_id ON dbo.grant_applications(member_id);
CREATE INDEX IX_grant_applications_isppd_reg_no ON dbo.grant_applications(isppd_reg_no);
CREATE INDEX IX_grant_applications_grant_type ON dbo.grant_applications(grant_type);
CREATE INDEX IX_grant_applications_status ON dbo.grant_applications(status);

CREATE TABLE dbo.grant_attachments (
    id INT IDENTITY(1,1) PRIMARY KEY,
    application_id INT NOT NULL,
    attachment_key NVARCHAR(100) NOT NULL,
    attachment_label NVARCHAR(300) NOT NULL,
    original_filename NVARCHAR(255) NOT NULL,
    stored_filename NVARCHAR(255) NOT NULL,
    stored_path NVARCHAR(500) NOT NULL,
    content_type NVARCHAR(120) NOT NULL,
    file_size INT NOT NULL,
    uploaded_at DATETIME2 NOT NULL DEFAULT SYSUTCDATETIME(),
    CONSTRAINT FK_grant_attachments_app FOREIGN KEY (application_id)
        REFERENCES dbo.grant_applications(id) ON DELETE CASCADE
);

CREATE INDEX IX_grant_attachments_app_id ON dbo.grant_attachments(application_id);
