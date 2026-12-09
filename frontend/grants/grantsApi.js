const API_BASE = import.meta.env.VITE_API_BASE || "/api/grants";

async function apiFetch(path, { regNo, method = "GET", body } = {}) {
  const headers = {};
  if (regNo) {
    headers["X-Member-Reg-No"] = regNo;
  }
  if (body !== undefined) {
    headers["Content-Type"] = "application/json";
  }

  const res = await fetch(`${API_BASE}${path}`, {
    method,
    headers,
    body: body !== undefined ? JSON.stringify(body) : undefined,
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
  loginByMobile: (mobileNo, regNo = null) =>
    apiFetch("/login/mobile", {
      method: "POST",
      body: { mobile_no: mobileNo, reg_no: regNo },
    }),
  getPortalContext: (regNo) => apiFetch("/me", { regNo }),
  listApplications: (regNo) => apiFetch("/applications", { regNo }),
  saveDraft: (regNo, payload) =>
    apiFetch("/applications/draft", { regNo, method: "POST", body: payload }),
  submitApplication: (regNo, appId) =>
    apiFetch(`/applications/${appId}/submit`, { regNo, method: "POST" }),
};
