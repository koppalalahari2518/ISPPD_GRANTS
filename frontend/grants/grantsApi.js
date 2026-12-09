const API_BASE = import.meta.env.VITE_API_BASE || "/api/grants";

async function apiFetch(path, { regNo, method = "GET", body, isFormData = false } = {}) {
  const headers = {};
  if (regNo) {
    headers["X-Member-Reg-No"] = regNo;
  }
  if (!isFormData && body !== undefined) {
    headers["Content-Type"] = "application/json";
  }

  const res = await fetch(`${API_BASE}${path}`, {
    method,
    headers,
    body: isFormData ? body : body !== undefined ? JSON.stringify(body) : undefined,
  });

  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    const err = new Error(
      typeof data.detail === "string"
        ? data.detail
        : data.detail?.message || "Request failed"
    );
    err.errors = data.detail?.errors || [];
    throw err;
  }
  return data;
}

export const grantsApi = {
  listTestMembers: ({ q = "", membershipType = "", limit = 50 } = {}) => {
    const params = new URLSearchParams();
    if (q.trim()) params.set("q", q.trim());
    if (membershipType) params.set("membership_type", membershipType);
    params.set("limit", String(limit));
    return apiFetch(`/test/members?${params.toString()}`);
  },
  loginByMobile: (mobileNo, regNo = null) =>
    apiFetch("/login/mobile", {
      method: "POST",
      body: { mobile_no: mobileNo, reg_no: regNo },
    }),
  getPortalContext: (regNo) => apiFetch("/me", { regNo }),
  listApplications: (regNo) => apiFetch("/applications", { regNo }),
  saveDraft: (regNo, payload) =>
    apiFetch("/applications/draft", { regNo, method: "POST", body: payload }),
  uploadAttachment: (regNo, appId, attachmentKey, file) => {
    const form = new FormData();
    form.append("attachment_key", attachmentKey);
    form.append("file", file);
    return apiFetch(`/applications/${appId}/attachments`, {
      regNo,
      method: "POST",
      body: form,
      isFormData: true,
    });
  },
  deleteAttachment: (regNo, appId, attachmentKey) =>
    apiFetch(`/applications/${appId}/attachments/${attachmentKey}`, {
      regNo,
      method: "DELETE",
    }),
  submitApplication: (regNo, appId) =>
    apiFetch(`/applications/${appId}/submit`, { regNo, method: "POST" }),
  getExportUrl: (regNo, appId, packageType) =>
    `${API_BASE}/applications/${appId}/export/${packageType}?reg_no=${encodeURIComponent(regNo)}`,
};
