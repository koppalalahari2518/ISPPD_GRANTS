import React, { useEffect, useMemo, useState } from "react";
import DynamicFormField from "./DynamicFormField";
import GanttBuilder from "./GanttBuilder";
import { grantsApi } from "./grantsApi";
import "./grants.css";

const EMPTY_DECLARATION = {
  declaration_accepted: false,
  declaration_place: "",
  declaration_date: new Date().toISOString().slice(0, 10),
  pi_signature_name: "",
  copi_place: "",
  copi_date: "",
  copi_signature_name: "",
  countersign_name: "",
  countersign_designation: "",
  countersign_address: "",
  countersign_isppd_no: "",
  countersign_mobile: "",
  countersign_email: "",
};

export default function GrantPortal({ memberRegNo: externalRegNo = null, onClose = null }) {
  const [activeRegNo, setActiveRegNo] = useState(externalRegNo || "");

  const [mobileInput, setMobileInput] = useState("");
  const [regNoVerifyInput, setRegNoVerifyInput] = useState("");
  const [needsRegVerification, setNeedsRegVerification] = useState(false);
  const [loginLoading, setLoginLoading] = useState(false);
  const [loginError, setLoginError] = useState("");

  const [portalContext, setPortalContext] = useState(null);
  const [applications, setApplications] = useState([]);

  const [selectedGrantType, setSelectedGrantType] = useState("");
  const [editingAppId, setEditingAppId] = useState(null);
  const [appStatus, setAppStatus] = useState("DRAFT");
  const [appNumber, setAppNumber] = useState("");

  const [part1, setPart1] = useState({});
  const [part2, setPart2] = useState({});
  const [part3, setPart3] = useState({});
  const [timeline, setTimeline] = useState([]);
  const [declaration, setDeclaration] = useState(EMPTY_DECLARATION);
  const [attachments, setAttachments] = useState([]);

  const [loading, setLoading] = useState(false);
  const [saving, setSaving] = useState(false);
  const [uploadingKey, setUploadingKey] = useState(null);
  const [banner, setBanner] = useState(null);
  const [validationErrors, setValidationErrors] = useState([]);

  // Sync external member identity when embedded in live ISPPD portal
  useEffect(() => {
    if (externalRegNo) {
      setActiveRegNo(externalRegNo);
    }
  }, [externalRegNo]);

  const handleMobileLogin = async (e) => {
    if (e) e.preventDefault();
    const numToTry = mobileInput.trim();
    if (!numToTry) {
      setLoginError("Please enter your registered mobile number.");
      return;
    }
    setLoginLoading(true);
    setLoginError("");
    try {
      const regToSend = needsRegVerification ? regNoVerifyInput.trim() || null : null;
      const res = await grantsApi.loginByMobile(numToTry, regToSend);
      if (res.multiple_matches) {
        setNeedsRegVerification(true);
        setLoginError(
          res.message ||
            "More than one profile matches this mobile number. Please enter your ISPPD Registration No."
        );
      } else if (res.member?.isppd_reg_no) {
        setNeedsRegVerification(false);
        setRegNoVerifyInput("");
        setActiveRegNo(res.member.isppd_reg_no);
      }
    } catch (err) {
      setLoginError(err.message);
    } finally {
      setLoginLoading(false);
    }
  };

  const handleLogout = () => {
    setActiveRegNo("");
    setPortalContext(null);
    setApplications([]);
    setNeedsRegVerification(false);
    setRegNoVerifyInput("");
    setLoginError("");
    setBanner(null);
    setValidationErrors([]);
  };

  // Load member profile, auto-filtered grants, and member's saved applications
  useEffect(() => {
    if (!activeRegNo) {
      setPortalContext(null);
      return;
    }
    setLoading(true);
    setBanner(null);
    setValidationErrors([]);

    Promise.all([
      grantsApi.getPortalContext(activeRegNo),
      grantsApi.listApplications(activeRegNo),
    ])
      .then(([ctx, apps]) => {
        setPortalContext(ctx);
        setApplications(apps);

        const defaultGrant =
          ctx.available_grants.find((g) => g.is_eligible)?.grant_type ||
          ctx.available_grants[0]?.grant_type ||
          "";
        resetForm(defaultGrant, ctx.prefilled_part1, ctx.member.name);
      })
      .catch((err) => {
        setBanner({ type: "error", text: err.message });
      })
      .finally(() => setLoading(false));
  }, [activeRegNo]);

  const resetForm = (grantType, prefilledPart1, memberName = "") => {
    setEditingAppId(null);
    setAppStatus("DRAFT");
    setAppNumber("");
    setSelectedGrantType(grantType);
    setPart1({ ...(prefilledPart1 || {}) });
    setPart2({});
    setPart3({});
    setTimeline([]);
    setAttachments([]);
    setDeclaration({
      ...EMPTY_DECLARATION,
      pi_signature_name: memberName,
    });
    setValidationErrors([]);
  };

  const activeGrantSpec = useMemo(() => {
    if (!portalContext) return null;
    return (
      portalContext.available_grants.find(
        (g) => g.grant_type === selectedGrantType
      ) || null
    );
  }, [portalContext, selectedGrantType]);

  const handleGrantDropdownChange = (newType) => {
    if (!portalContext) return;
    resetForm(
      newType,
      portalContext.prefilled_part1,
      portalContext.member.name
    );
    setBanner(null);
  };

  const loadExistingApplication = (app) => {
    setEditingAppId(app.id);
    setAppStatus(app.status);
    setAppNumber(app.application_number);
    setSelectedGrantType(app.grant_type);
    setPart1(app.part1 || {});
    setPart2(app.part2 || {});
    setPart3(app.part3 || {});
    setTimeline(app.timeline || []);
    setAttachments(app.attachments || []);
    setDeclaration({
      declaration_accepted: Boolean(app.declaration_accepted),
      declaration_place: app.declaration_place || "",
      declaration_date: app.declaration_date || "",
      pi_signature_name: app.pi_signature_name || "",
      copi_place: app.copi_place || "",
      copi_date: app.copi_date || "",
      copi_signature_name: app.copi_signature_name || "",
      countersign_name: app.countersign_name || "",
      countersign_designation: app.countersign_designation || "",
      countersign_address: app.countersign_address || "",
      countersign_isppd_no: app.countersign_isppd_no || "",
      countersign_mobile: app.countersign_mobile || "",
      countersign_email: app.countersign_email || "",
    });
    setValidationErrors([]);
    setBanner({
      type: "info",
      text: `Loaded ${app.status} application ${app.application_number}.`,
    });
  };

  const buildPayload = () => ({
    application_id: editingAppId,
    grant_type: selectedGrantType,
    part1,
    part2,
    part3,
    timeline,
    declaration_accepted: declaration.declaration_accepted,
    declaration_place: declaration.declaration_place || null,
    declaration_date: declaration.declaration_date || null,
    pi_signature_name: declaration.pi_signature_name || null,
    copi_place: declaration.copi_place || null,
    copi_date: declaration.copi_date || null,
    copi_signature_name: declaration.copi_signature_name || null,
    countersign_name: declaration.countersign_name || null,
    countersign_designation: declaration.countersign_designation || null,
    countersign_address: declaration.countersign_address || null,
    countersign_isppd_no: declaration.countersign_isppd_no || null,
    countersign_mobile: declaration.countersign_mobile || null,
    countersign_email: declaration.countersign_email || null,
  });

  const refreshAppsList = async () => {
    const apps = await grantsApi.listApplications(activeRegNo);
    setApplications(apps);
  };

  const handleSaveDraft = async () => {
    if (!selectedGrantType) return null;
    setSaving(true);
    setBanner(null);
    setValidationErrors([]);
    try {
      const saved = await grantsApi.saveDraft(activeRegNo, buildPayload());
      setEditingAppId(saved.id);
      setAppNumber(saved.application_number);
      setAppStatus(saved.status);
      setAttachments(saved.attachments || []);
      await refreshAppsList();
      setBanner({
        type: "success",
        text: `Draft saved (${saved.application_number}). You can now upload enclosures or submit.`,
      });
      return saved;
    } catch (err) {
      setBanner({ type: "error", text: err.message });
      return null;
    } finally {
      setSaving(false);
    }
  };

  const handleUploadFile = async (attachmentKey, file) => {
    if (!file) return;
    setUploadingKey(attachmentKey);
    setBanner(null);
    try {
      let targetAppId = editingAppId;
      if (!targetAppId) {
        const saved = await grantsApi.saveDraft(activeRegNo, buildPayload());
        targetAppId = saved.id;
        setEditingAppId(saved.id);
        setAppNumber(saved.application_number);
      }
      const updated = await grantsApi.uploadAttachment(
        activeRegNo,
        targetAppId,
        attachmentKey,
        file
      );
      setAttachments(updated.attachments || []);
      await refreshAppsList();
      setBanner({ type: "success", text: `Uploaded enclosure: ${file.name}` });
    } catch (err) {
      setBanner({ type: "error", text: err.message });
    } finally {
      setUploadingKey(null);
    }
  };

  const handleRemoveFile = async (attachmentKey) => {
    if (!editingAppId) return;
    try {
      const updated = await grantsApi.deleteAttachment(
        activeRegNo,
        editingAppId,
        attachmentKey
      );
      setAttachments(updated.attachments || []);
      await refreshAppsList();
    } catch (err) {
      setBanner({ type: "error", text: err.message });
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setSaving(true);
    setBanner(null);
    setValidationErrors([]);

    try {
      const saved = await grantsApi.saveDraft(activeRegNo, buildPayload());
      setEditingAppId(saved.id);
      setAppNumber(saved.application_number);

      const submitted = await grantsApi.submitApplication(activeRegNo, saved.id);
      setAppStatus(submitted.status);
      setAttachments(submitted.attachments || []);
      await refreshAppsList();
      setBanner({
        type: "success",
        text: `Application ${submitted.application_number} submitted! Download Folder 1 & Folder 2 (Blinded Part III) below.`,
      });
    } catch (err) {
      setValidationErrors(err.errors || []);
      setBanner({ type: "error", text: err.message });
    } finally {
      setSaving(false);
    }
  };

  const isLocked = appStatus === "SUBMITTED";
  const isResearchGrant =
    selectedGrantType === "RESEARCH_LIFE" ||
    selectedGrantType === "RESEARCH_STUDENT";
  const totalBudget =
    Number(part2.budget_consumable || 0) +
    Number(part2.budget_non_consumable || 0) +
    Number(part2.budget_manpower || 0);

  const attachedByKey = useMemo(() => {
    const map = {};
    for (const a of attachments) map[a.attachment_key] = a;
    return map;
  }, [attachments]);

  return (
    <div className="isppd-grants-scope">
      <div className="isppd-container">
      <header className="portal-header">
        <div className="brand-block">
          <div className="brand-emblem" aria-hidden="true">
            <svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
              <path d="M12 2L3 7v6c0 5.55 3.84 10.74 9 12 5.16-1.26 9-6.45 9-12V7l-9-5z" />
              <path d="M9 12l2 2 4-4" />
            </svg>
          </div>
          <div>
            <div className="header-eyebrow">Indian Society of Pedodontics and Preventive Dentistry</div>
            <h1>ISPPD Grant Applications — 2026-27</h1>
          </div>
        </div>

        <div className="header-actions">
          <span className="deadline-badge">Last Date: 1st July 2026</span>
          {onClose && (
            <button
              type="button"
              className="btn-logout"
              onClick={onClose}
            >
              Back to Portal
            </button>
          )}
          {!externalRegNo && activeRegNo && (
            <button
              type="button"
              className="btn-logout"
              onClick={handleLogout}
            >
              Logout
            </button>
          )}
        </div>
      </header>

      {!externalRegNo && !activeRegNo && !loading && (
        <div className="login-layout">
          <aside className="card login-schemes-panel">
            <span className="eyebrow-pill">2026-27 Grant Cycle</span>
            <h2>Available Grant Schemes</h2>
            <p className="muted-note">
              Grant types and rules automatically unlock based on your registered ISPPD membership category.
            </p>

            <div className="scheme-preview-list">
              <div className="scheme-preview-item">
                <div className="scheme-preview-top">
                  <strong>ISPPD Travel Grant Application</strong>
                  <span className="pill pill-life">Life Members</span>
                </div>
                <div className="scheme-preview-meta">02 Grants • Rs. 50,000/- each</div>
              </div>

              <div className="scheme-preview-item">
                <div className="scheme-preview-top">
                  <strong>ISPPD Research Assistance Grant</strong>
                  <span className="pill pill-life">Life Members</span>
                </div>
                <div className="scheme-preview-meta">10 Grants • Rs. 25,000/- each</div>
              </div>

              <div className="scheme-preview-item">
                <div className="scheme-preview-top">
                  <strong>ISPPD Research Assistance Grant</strong>
                  <span className="pill pill-student">Student Members</span>
                </div>
                <div className="scheme-preview-meta">25 Grants • Rs. 10,000/- each (1st &amp; 2nd Yr PG)</div>
              </div>
            </div>

            <ul className="scheme-highlights">
              <li>Personal details auto-filled from your ISPPD membership record</li>
              <li>Word-count, CTRI &amp; mandatory enclosure validation built in</li>
              <li>Instant 2-Folder PDF &amp; Blinded Part III ZIP export on submission</li>
            </ul>
          </aside>

          <section className="card login-card">
            <div className="login-icon-circle" aria-hidden="true">
              <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                <rect x="5" y="2" width="14" height="20" rx="2" ry="2" />
                <line x1="12" y1="18" x2="12.01" y2="18" />
              </svg>
            </div>
            <h2>Member Sign In</h2>
            <p className="muted-note">
              Enter your registered mobile number to verify your membership and load your personalized grant application form.
            </p>

            <form className="login-form-stack" onSubmit={handleMobileLogin}>
              <div className="field-group">
                <label className="field-label" htmlFor="mobile-login-input">
                  <span>Registered Mobile Number</span>
                </label>
                <div className="phone-input-wrap">
                  <span className="phone-prefix">+91</span>
                  <input
                    id="mobile-login-input"
                    type="tel"
                    value={mobileInput}
                    onChange={(e) => {
                      setMobileInput(e.target.value);
                      setNeedsRegVerification(false);
                      setRegNoVerifyInput("");
                    }}
                    placeholder="Enter 10-digit mobile number"
                    required
                  />
                </div>
              </div>

              {needsRegVerification && (
                <div className="field-group">
                  <label className="field-label" htmlFor="reg-verify-input">
                    <span>ISPPD Registration No.</span>
                  </label>
                  <input
                    id="reg-verify-input"
                    type="text"
                    value={regNoVerifyInput}
                    onChange={(e) => setRegNoVerifyInput(e.target.value)}
                    placeholder="e.g. L-1234 or S-1234/26"
                    required
                  />
                </div>
              )}

              <button type="submit" className="btn-primary btn-full" disabled={loginLoading}>
                {loginLoading ? "Verifying Membership..." : "Continue to Grant Portal"}
              </button>
            </form>

            {loginError && <div className="alert alert-error" style={{ marginTop: 14, marginBottom: 0 }}>{loginError}</div>}

            <p className="login-footer-note">
              Queries regarding grant submissions: <strong>grants@isppd.org.in</strong>
            </p>
          </section>
        </div>
      )}

      {loading && <div className="card loading-card">Loading your ISPPD member profile &amp; eligible forms...</div>}

      {portalContext && (
        <>
          <section className="card member-strip">
            <div className="member-identity">
              <div className="member-avatar" aria-hidden="true">
                {(portalContext.member.name || "M")
                  .replace(/^Dr\.?\s*/i, "")
                  .trim()
                  .split(/\s+/)
                  .slice(0, 2)
                  .map((w) => w[0]?.toUpperCase() || "")
                  .join("")}
              </div>
              <div>
                <div className="member-name-row">
                  <strong>{portalContext.member.name}</strong>
                  <span
                    className={`pill ${
                      portalContext.member.membership_type === "LIFE"
                        ? "pill-life"
                        : "pill-student"
                    }`}
                  >
                    {portalContext.member.membership_type} MEMBER
                  </span>
                </div>
                <div className="muted-note">
                  ISPPD Reg: <strong>{portalContext.member.isppd_reg_no}</strong> •{" "}
                  {portalContext.member.mobile_phone ? `Mob: ${portalContext.member.mobile_phone} • ` : ""}
                  {portalContext.member.affiliation || portalContext.member.city_state || "ISPPD Directory"}
                  {portalContext.member.pg_year
                    ? ` • PG Year ${portalContext.member.pg_year}`
                    : ""}
                </div>
              </div>
            </div>

            <div className="grant-selector-box">
              <label htmlFor="grant-type-select">
                <strong>Select Grant Type</strong> (auto-filtered for{" "}
                {portalContext.member.membership_type} members):
              </label>
              <select
                id="grant-type-select"
                value={selectedGrantType}
                onChange={(e) => handleGrantDropdownChange(e.target.value)}
              >
                {portalContext.available_grants.map((g) => (
                  <option key={g.grant_type} value={g.grant_type}>
                    {g.short_label}
                    {!g.is_eligible ? " [Not Eligible]" : ""}
                  </option>
                ))}
              </select>
            </div>
          </section>

          {applications.length > 0 && (
            <section className="card">
              <div className="section-header-row">
                <h3>Your Drafts & Submitted Applications</h3>
                {editingAppId && (
                  <button
                    type="button"
                    className="btn-secondary btn-sm"
                    onClick={() =>
                      resetForm(
                        selectedGrantType,
                        portalContext.prefilled_part1,
                        portalContext.member.name
                      )
                    }
                  >
                    + Start New Application
                  </button>
                )}
              </div>
              <div className="apps-list">
                {applications.map((app) => (
                  <div key={app.id} className="app-row">
                    <div>
                      <strong>{app.application_number}</strong> •{" "}
                      <span>{app.grant_type}</span> •{" "}
                      <span
                        className={`pill ${
                          app.status === "SUBMITTED"
                            ? "pill-submitted"
                            : "pill-draft"
                        }`}
                      >
                        {app.status}
                      </span>
                    </div>
                    <div className="app-actions">
                      <button
                        type="button"
                        className="btn-secondary btn-sm"
                        onClick={() => loadExistingApplication(app)}
                      >
                        {app.status === "SUBMITTED" ? "View" : "Resume Draft"}
                      </button>
                      <a
                        className="btn-link btn-sm"
                        href={grantsApi.getExportUrl(
                          activeRegNo,
                          app.id,
                          "folder1"
                        )}
                        target="_blank"
                        rel="noreferrer"
                      >
                        Folder 1 PDF
                      </a>
                      <a
                        className="btn-link btn-sm"
                        href={grantsApi.getExportUrl(
                          activeRegNo,
                          app.id,
                          "folder2"
                        )}
                        target="_blank"
                        rel="noreferrer"
                      >
                        Folder 2 (Blinded)
                      </a>
                      <a
                        className="btn-link btn-sm"
                        href={grantsApi.getExportUrl(activeRegNo, app.id, "zip")}
                        target="_blank"
                        rel="noreferrer"
                      >
                        2-Folder ZIP
                      </a>
                    </div>
                  </div>
                ))}
              </div>
            </section>
          )}

          {banner && (
            <div className={`alert alert-${banner.type}`}>{banner.text}</div>
          )}

          {validationErrors.length > 0 && (
            <div className="alert alert-error">
              <strong>Please resolve the following before submitting:</strong>
              <ul>
                {validationErrors.map((err, i) => (
                  <li key={i}>{err}</li>
                ))}
              </ul>
            </div>
          )}

          {activeGrantSpec && (
            <form onSubmit={handleSubmit}>
              <section className="card grant-overview">
                <div className="section-header-row">
                  <div>
                    <h2>{activeGrantSpec.title}</h2>
                    <p className="muted-note">
                      {activeGrantSpec.eligibility_summary}
                    </p>
                  </div>
                  <div className="grant-meta-badges">
                    <span className="pill pill-amount">
                      Rs. {activeGrantSpec.amount_inr.toLocaleString("en-IN")} each
                    </span>
                    <span className="pill pill-quota">
                      Total {activeGrantSpec.total_grants} Grants
                    </span>
                    {appNumber && (
                      <span className="pill pill-draft">{appNumber}</span>
                    )}
                  </div>
                </div>

                {!activeGrantSpec.is_eligible && (
                  <div className="alert alert-warning">
                    <strong>Eligibility Notice:</strong> You cannot submit this grant
                    type because:
                    <ul>
                      {activeGrantSpec.ineligibility_reasons.map((r, idx) => (
                        <li key={idx}>{r}</li>
                      ))}
                    </ul>
                  </div>
                )}
              </section>

              <nav className="step-nav" aria-label="Form sections">
                <a href="#section-part1">1. Personal Details</a>
                <a href="#section-part2">2. Application Details</a>
                <a href="#section-part3">3. Blinded Information</a>
                <a href="#section-enclosures">4. Enclosures</a>
                <a href="#section-terms">5. Terms &amp; Sign</a>
              </nav>

              <section id="section-part1" className="card">
                <div className="section-title-badge">Part I</div>
                <h3>Personal Details (Auto-filled from Portal)</h3>
                <div className="form-grid">
                  {portalContext.part1_fields.map((field) => (
                    <DynamicFormField
                      key={field.name}
                      field={field}
                      value={part1[field.name]}
                      valuesMap={part1}
                      disabled={isLocked}
                      onChange={(k, v) => setPart1({ ...part1, [k]: v })}
                    />
                  ))}
                </div>
              </section>

              <section id="section-part2" className="card">
                <div className="section-title-badge">Part II</div>
                <h3>Application Details</h3>
                <div className="form-grid">
                  {activeGrantSpec.part2_fields.map((field) => (
                    <DynamicFormField
                      key={field.name}
                      field={field}
                      value={part2[field.name]}
                      valuesMap={part2}
                      disabled={isLocked}
                      onChange={(k, v) => setPart2({ ...part2, [k]: v })}
                    />
                  ))}
                </div>
                {isResearchGrant && (
                  <div className="budget-total">
                    Total Proposed Budget: <strong>Rs. {totalBudget.toLocaleString("en-IN")}</strong>
                  </div>
                )}
              </section>

              <section id="section-part3" className="card">
                <div className="section-title-badge">Part III (Blinded)</div>
                <h3>Blinded Evaluation Information</h3>
                <div className="alert alert-danger-outline">
                  <strong>IMPORTANT:</strong> {activeGrantSpec.part3_warning}
                </div>
                <div className="form-grid">
                  {activeGrantSpec.part3_fields.map((field) => (
                    <DynamicFormField
                      key={field.name}
                      field={field}
                      value={part3[field.name]}
                      valuesMap={part3}
                      disabled={isLocked}
                      onChange={(k, v) => setPart3({ ...part3, [k]: v })}
                    />
                  ))}
                </div>

                {activeGrantSpec.has_timeline_gantt && (
                  <GanttBuilder
                    rows={timeline}
                    onChange={setTimeline}
                    disabled={isLocked}
                  />
                )}
              </section>

              <section id="section-enclosures" className="card">
                <div className="section-title-badge">Enclosures</div>
                <h3>Enclosures / Attachments</h3>
                <p className="muted-note">
                  Accepted formats: PDF, PNG, JPG, DOC, DOCX (max 10 MB per file).
                </p>
                <div className="attachments-list">
                  {activeGrantSpec.attachments.map((att) => {
                    const existing = attachedByKey[att.key];
                    const isRequired =
                      att.required || (att.required_if_rct && Boolean(part3.is_rct));
                    return (
                      <div key={att.key} className="attachment-row">
                        <div className="attachment-info">
                          <strong>{att.label}</strong>
                          {isRequired ? (
                            <span className="req-badge">Mandatory</span>
                          ) : (
                            <span className="opt-badge">Optional / Conditional</span>
                          )}
                          {existing && (
                            <div className="uploaded-meta">
                              Uploaded: <code>{existing.original_filename}</code> (
                              {(existing.file_size / 1024).toFixed(1)} KB)
                            </div>
                          )}
                        </div>
                        {!isLocked && (
                          <div className="attachment-controls">
                            <label className="upload-btn">
                              {uploadingKey === att.key
                                ? "Uploading..."
                                : existing
                                ? "Replace File"
                                : "Upload File"}
                              <input
                                type="file"
                                accept=".pdf,.png,.jpg,.jpeg,.doc,.docx"
                                disabled={uploadingKey === att.key}
                                onChange={(e) => {
                                  const f = e.target.files?.[0];
                                  if (f) handleUploadFile(att.key, f);
                                  e.target.value = "";
                                }}
                              />
                            </label>
                            {existing && (
                              <button
                                type="button"
                                className="btn-danger btn-sm"
                                onClick={() => handleRemoveFile(att.key)}
                              >
                                Remove
                              </button>
                            )}
                          </div>
                        )}
                      </div>
                    );
                  })}
                </div>
              </section>

              <section id="section-terms" className="card">
                <div className="section-title-badge">Final Step</div>
                <h3>Terms &amp; Conditions, Declaration &amp; Countersign</h3>
                {activeGrantSpec.cooling_off_notice && (
                  <p className="tnc-notice">{activeGrantSpec.cooling_off_notice}</p>
                )}
                <h4>{activeGrantSpec.terms_heading || "Terms and conditions of the grant:"}</h4>
                <div className="tnc-verbatim-list">
                  {activeGrantSpec.terms_and_conditions.map((item, idx) => (
                    <p key={idx} className="tnc-verbatim-item">
                      {item}
                    </p>
                  ))}
                </div>
                {activeGrantSpec.release_note && (
                  <p className="tnc-release-note">{activeGrantSpec.release_note}</p>
                )}

                <h4>Declaration</h4>
                <label className="checkbox-row declaration-check">
                  <input
                    type="checkbox"
                    checked={declaration.declaration_accepted}
                    disabled={isLocked}
                    onChange={(e) =>
                      setDeclaration({
                        ...declaration,
                        declaration_accepted: e.target.checked,
                      })
                    }
                  />
                  <span>
                    {(activeGrantSpec.declaration_text || "").replace(
                      "{name}",
                      portalContext.member.name
                    )}
                  </span>
                </label>

                <div className="form-grid">
                  <div className="field-group">
                    <label className="field-label">
                      <span>Place *</span>
                    </label>
                    <input
                      type="text"
                      value={declaration.declaration_place}
                      disabled={isLocked}
                      onChange={(e) =>
                        setDeclaration({
                          ...declaration,
                          declaration_place: e.target.value,
                        })
                      }
                    />
                  </div>
                  <div className="field-group">
                    <label className="field-label">
                      <span>Date *</span>
                    </label>
                    <input
                      type="date"
                      value={declaration.declaration_date}
                      disabled={isLocked}
                      onChange={(e) =>
                        setDeclaration({
                          ...declaration,
                          declaration_date: e.target.value,
                        })
                      }
                    />
                  </div>
                  <div className="field-group">
                    <label className="field-label">
                      <span>Name / Digital Signature of Applicant (PI) *</span>
                    </label>
                    <input
                      type="text"
                      value={declaration.pi_signature_name}
                      disabled={isLocked}
                      onChange={(e) =>
                        setDeclaration({
                          ...declaration,
                          pi_signature_name: e.target.value,
                        })
                      }
                    />
                  </div>
                </div>

                {activeGrantSpec.has_copi_signature && (
                  <div className="sub-section">
                    <h4>Co-PI Declaration (If Applicable)</h4>
                    <div className="form-grid">
                      <div className="field-group">
                        <label className="field-label"><span>Co-PI Place</span></label>
                        <input
                          type="text"
                          value={declaration.copi_place}
                          disabled={isLocked}
                          onChange={(e) =>
                            setDeclaration({ ...declaration, copi_place: e.target.value })
                          }
                        />
                      </div>
                      <div className="field-group">
                        <label className="field-label"><span>Co-PI Date</span></label>
                        <input
                          type="date"
                          value={declaration.copi_date}
                          disabled={isLocked}
                          onChange={(e) =>
                            setDeclaration({ ...declaration, copi_date: e.target.value })
                          }
                        />
                      </div>
                      <div className="field-group">
                        <label className="field-label"><span>Name of Co-PI</span></label>
                        <input
                          type="text"
                          value={declaration.copi_signature_name}
                          disabled={isLocked}
                          onChange={(e) =>
                            setDeclaration({
                              ...declaration,
                              copi_signature_name: e.target.value,
                            })
                          }
                        />
                      </div>
                    </div>
                  </div>
                )}

                <div className="sub-section">
                  <h4>{activeGrantSpec.countersign_heading}</h4>
                  <div className="form-grid">
                    <div className="field-group">
                      <label className="field-label"><span>Name *</span></label>
                      <input
                        type="text"
                        value={declaration.countersign_name}
                        disabled={isLocked}
                        onChange={(e) =>
                          setDeclaration({
                            ...declaration,
                            countersign_name: e.target.value,
                          })
                        }
                      />
                    </div>
                    <div className="field-group">
                      <label className="field-label"><span>Designation *</span></label>
                      <input
                        type="text"
                        value={declaration.countersign_designation}
                        disabled={isLocked}
                        onChange={(e) =>
                          setDeclaration({
                            ...declaration,
                            countersign_designation: e.target.value,
                          })
                        }
                      />
                    </div>
                    <div className="field-group full-width">
                      <label className="field-label"><span>Complete Address *</span></label>
                      <textarea
                        rows={2}
                        value={declaration.countersign_address}
                        disabled={isLocked}
                        onChange={(e) =>
                          setDeclaration({
                            ...declaration,
                            countersign_address: e.target.value,
                          })
                        }
                      />
                    </div>
                    {activeGrantSpec.countersign_extra_fields && (
                      <>
                        <div className="field-group">
                          <label className="field-label"><span>ISPPD Number *</span></label>
                          <input
                            type="text"
                            value={declaration.countersign_isppd_no}
                            disabled={isLocked}
                            onChange={(e) =>
                              setDeclaration({
                                ...declaration,
                                countersign_isppd_no: e.target.value,
                              })
                            }
                          />
                        </div>
                        <div className="field-group">
                          <label className="field-label"><span>Mobile Number *</span></label>
                          <input
                            type="text"
                            value={declaration.countersign_mobile}
                            disabled={isLocked}
                            onChange={(e) =>
                              setDeclaration({
                                ...declaration,
                                countersign_mobile: e.target.value,
                              })
                            }
                          />
                        </div>
                        <div className="field-group">
                          <label className="field-label"><span>Email ID *</span></label>
                          <input
                            type="email"
                            value={declaration.countersign_email}
                            disabled={isLocked}
                            onChange={(e) =>
                              setDeclaration({
                                ...declaration,
                                countersign_email: e.target.value,
                              })
                            }
                          />
                        </div>
                      </>
                    )}
                  </div>
                </div>
              </section>

              {banner && (
                <div className={`alert alert-${banner.type}`} style={{ marginTop: 12 }}>
                  {banner.text}
                </div>
              )}

              {validationErrors.length > 0 && (
                <div className="alert alert-error" style={{ marginTop: 12 }}>
                  <strong>Please resolve the following before submitting:</strong>
                  <ul>
                    {validationErrors.map((err, i) => (
                      <li key={i}>{err}</li>
                    ))}
                  </ul>
                </div>
              )}

              {isLocked && editingAppId && (
                <section className="card submitted-success-card">
                  <h3>Application Submitted Successfully</h3>
                  <p className="muted-note">
                    Application <strong>{appNumber}</strong> is locked and submitted. Download your official two-folder packages below:
                  </p>
                  <div className="app-actions" style={{ marginTop: 12 }}>
                    <a
                      className="btn-link"
                      href={grantsApi.getExportUrl(activeRegNo, editingAppId, "folder1")}
                      target="_blank"
                      rel="noreferrer"
                    >
                      Download Folder 1 PDF (Full Signed + Enclosures)
                    </a>
                    <a
                      className="btn-link"
                      href={grantsApi.getExportUrl(activeRegNo, editingAppId, "folder2")}
                      target="_blank"
                      rel="noreferrer"
                    >
                      Download Folder 2 PDF (Blinded Part III Only)
                    </a>
                    <a
                      className="btn-primary"
                      style={{ textDecoration: "none" }}
                      href={grantsApi.getExportUrl(activeRegNo, editingAppId, "zip")}
                      target="_blank"
                      rel="noreferrer"
                    >
                      Download 2-Folder ZIP Package
                    </a>
                  </div>
                </section>
              )}

              {!isLocked && (
                <div className="submit-bar">
                  <button
                    type="button"
                    className="btn-secondary"
                    disabled={saving}
                    onClick={handleSaveDraft}
                  >
                    {saving ? "Saving..." : "Save Draft"}
                  </button>
                  <button
                    type="submit"
                    className="btn-primary"
                    disabled={saving || !activeGrantSpec.is_eligible}
                  >
                    {saving ? "Submitting..." : "Submit Application & Generate 2-Folder PDFs"}
                  </button>
                </div>
              )}
            </form>
          )}
        </>
      )}
      </div>
    </div>
  );
}
