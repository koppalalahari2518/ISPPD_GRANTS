import React from "react";

export default function GanttBuilder({ rows, onChange, disabled }) {
  const addRow = () => {
    onChange([...rows, { task: "", start_month: 1, end_month: 3 }]);
  };

  const updateRow = (idx, key, value) => {
    const next = rows.map((r, i) => (i === idx ? { ...r, [key]: value } : r));
    onChange(next);
  };

  const removeRow = (idx) => {
    onChange(rows.filter((_, i) => i !== idx));
  };

  return (
    <div className="gantt-box">
      <div className="gantt-header">
        <strong>Project Timeline / Gantt Chart (Months 1–12)</strong>
        {!disabled && (
          <button type="button" className="btn-secondary btn-sm" onClick={addRow}>
            + Add Milestone
          </button>
        )}
      </div>

      {rows.length === 0 ? (
        <p className="muted-note">
          No milestones added yet. Add timeline rows below, describe in the notes box, or upload a Gantt chart image/PDF.
        </p>
      ) : (
        <table className="gantt-table">
          <thead>
            <tr>
              <th>Milestone / Activity</th>
              <th>Start Month</th>
              <th>End Month</th>
              <th>12-Month Visual</th>
              {!disabled && <th></th>}
            </tr>
          </thead>
          <tbody>
            {rows.map((row, idx) => (
              <tr key={idx}>
                <td>
                  <input
                    type="text"
                    placeholder="e.g., Ethical clearance & sample collection"
                    value={row.task}
                    disabled={disabled}
                    onChange={(e) => updateRow(idx, "task", e.target.value)}
                  />
                </td>
                <td>
                  <input
                    type="number"
                    min={1}
                    max={12}
                    value={row.start_month}
                    disabled={disabled}
                    onChange={(e) => updateRow(idx, "start_month", Number(e.target.value))}
                  />
                </td>
                <td>
                  <input
                    type="number"
                    min={1}
                    max={12}
                    value={row.end_month}
                    disabled={disabled}
                    onChange={(e) => updateRow(idx, "end_month", Number(e.target.value))}
                  />
                </td>
                <td>
                  <div className="gantt-bars">
                    {Array.from({ length: 12 }, (_, m) => {
                      const month = m + 1;
                      const active = month >= row.start_month && month <= row.end_month;
                      return (
                        <span
                          key={month}
                          title={`Month ${month}`}
                          className={`gantt-cell ${active ? "gantt-cell-active" : ""}`}
                        >
                          {month}
                        </span>
                      );
                    })}
                  </div>
                </td>
                {!disabled && (
                  <td>
                    <button
                      type="button"
                      className="btn-danger btn-sm"
                      onClick={() => removeRow(idx)}
                    >
                      Remove
                    </button>
                  </td>
                )}
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  );
}
