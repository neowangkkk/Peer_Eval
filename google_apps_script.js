// ============================================================
// Google Apps Script — paste this into your Google Sheet's
// Apps Script editor (Extensions > Apps Script)
// Then re-deploy: Deploy > Manage deployments > Edit > New version > Deploy
// ============================================================

function doPost(e) {
  var sheet = SpreadsheetApp.getActiveSpreadsheet().getActiveSheet();

  // Parse data sent as form field
  var data = JSON.parse(e.parameter.data);

  // Write headers on first row if the sheet is empty
  if (sheet.getLastRow() === 0) {
    var headers = [
      "Timestamp", "Evaluator",
      "Member 1 Name", "M1 Q1", "M1 Q2", "M1 Q3", "M1 Q4", "M1 Q5", "M1 Total",
      "Member 2 Name", "M2 Q1", "M2 Q2", "M2 Q3", "M2 Q4", "M2 Q5", "M2 Total",
      "Member 3 Name", "M3 Q1", "M3 Q2", "M3 Q3", "M3 Q4", "M3 Q5", "M3 Total",
      "Member 4 Name", "M4 Q1", "M4 Q2", "M4 Q3", "M4 Q4", "M4 Q5", "M4 Total",
      "Feedback: Effectiveness", "Feedback: Behaviors"
    ];
    sheet.appendRow(headers);
  }

  var row = [
    data.timestamp,
    data.evaluator_name
  ];

  for (var i = 1; i <= 4; i++) {
    row.push(data["member" + i + "_name"] || "");
    for (var j = 1; j <= 5; j++) {
      row.push(data["member" + i + "_q" + j] || 0);
    }
    row.push(data["member" + i + "_total"] || 0);
  }

  row.push(data.feedback_effectiveness || "");
  row.push(data.feedback_behaviors || "");

  sheet.appendRow(row);

  return ContentService.createTextOutput(
    JSON.stringify({ status: "success" })
  ).setMimeType(ContentService.MimeType.JSON);
}
