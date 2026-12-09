import React from "react";

export function countWords(text) {
  if (!text) return 0;
  const trimmed = String(text).trim();
  if (!trimmed) return 0;
  return trimmed.split(/\s+/).length;
}

export default function DynamicFormField({ field, value, valuesMap, onChange, disabled }) {
  if (field.conditional_on) {
    const depVal = valuesMap?.[field.conditional_on.field];
    if (depVal !== field.conditional_on.equals) {
      return null;
    }
  }

  const val = value ?? (field.type === "checkbox" ? false : "");
  const wordCount = field.max_words ? countWords(val) : null;
  const charCount = field.max_chars ? String(val).length : null;
  const overWords = field.max_words && wordCount > field.max_words;
  const overChars = field.max_chars && charCount > field.max_chars;

  return (
    <div className={`field-group ${field.type === "textarea" ? "full-width" : ""}`}>
      {field.type === "checkbox" ? (
        <label className="checkbox-row">
          <input
            type="checkbox"
            checked={Boolean(val)}
            disabled={disabled}
            onChange={(e) => onChange(field.name, e.target.checked)}
          />
          <span>{field.label}</span>
        </label>
      ) : (
        <>
          <label className="field-label">
            <span>
              {field.label}
              {field.required && <span className="req-star"> *</span>}
            </span>
            {field.max_words && (
              <span className={`counter ${overWords ? "counter-error" : ""}`}>
                {wordCount} / {field.max_words} words
              </span>
            )}
            {field.max_chars && (
              <span className={`counter ${overChars ? "counter-error" : ""}`}>
                {charCount} / {field.max_chars} chars
              </span>
            )}
          </label>

          {field.type === "textarea" ? (
            <textarea
              rows={field.max_words && field.max_words >= 300 ? 6 : 3}
              value={val}
              disabled={disabled}
              onChange={(e) => onChange(field.name, e.target.value)}
              className={overWords || overChars ? "input-error" : ""}
            />
          ) : field.type === "select" ? (
            <select
              value={val}
              disabled={disabled}
              onChange={(e) => onChange(field.name, e.target.value)}
            >
              <option value="">-- Select --</option>
              {(field.options || []).map((opt) => (
                <option key={opt} value={opt}>
                  {opt}
                </option>
              ))}
            </select>
          ) : (
            <input
              type={field.type || "text"}
              min={field.min}
              max={field.max}
              value={val}
              disabled={disabled}
              onChange={(e) => onChange(field.name, e.target.value)}
              className={overWords || overChars ? "input-error" : ""}
            />
          )}
        </>
      )}
    </div>
  );
}
