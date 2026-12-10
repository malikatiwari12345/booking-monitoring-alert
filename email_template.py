"""
====================================================
Booking Monitoring Alert - HTML Email Template
====================================================

Author  : Malika Tiwari
Project : Booking Monitoring Alert
Version : 3.2
====================================================
"""

from datetime import datetime


# ====================================================
# Create HTML Email
# ====================================================

def create_email_template(
    summary,
    report_status,
    report_reason,
    tenant_id,
    server_name,
    alert_details=None
):

    report_time = datetime.now().strftime("%d %B %Y %I:%M %p")

    today_success = summary["today_success"]
    today_failed = summary["today_failed"]

    yesterday_success = summary["yesterday_success"]
    last_week_success = summary["last_week_success"]

    # Historical failed counts are not available
    # in the dashboard.

    yesterday_failed = "N/A"
    last_week_failed = "N/A"

    yesterday_rate = "N/A"
    last_week_rate = "N/A"

    # ============================================
    # Status Color
    # ============================================

    if report_status == "🔴 ALERT":

        status_color = "#dc3545"
        status_background = "#fdecea"

    else:

        status_color = "#198754"
        status_background = "#eaf7ee"

    # ============================================
    # Alert Section
    # ============================================

    alert_section = ""

    if alert_details:

        alert_section = f"""
        <div style="
            border:1px solid #dc3545;
            background:#fff5f5;
            padding:15px;
            border-radius:8px;
            margin-top:20px;
        ">

        <h3 style="color:#dc3545;">
            🚨 Alert Details
        </h3>

        <table width="100%" cellpadding="8">

            <tr>
                <td><b>Hour</b></td>
                <td>{alert_details['hour']}</td>
            </tr>

            <tr>
                <td><b>Yesterday</b></td>
                <td>{alert_details['yesterday']}</td>
            </tr>

            <tr>
                <td><b>Today</b></td>
                <td>{alert_details['today']}</td>
            </tr>

            <tr>
                <td><b>Difference</b></td>
                <td>{alert_details['difference']}</td>
            </tr>

            <tr>
                <td><b>Failed</b></td>
                <td>{alert_details['failed']}</td>
            </tr>

        </table>

        </div>
        """

    # ============================================
    # HTML Email
    # ============================================

    html = f"""
<html>

<body style="
background:#f4f6f9;
font-family:Arial, Helvetica, sans-serif;
padding:30px;
">

<table
width="700"
align="center"
cellpadding="0"
cellspacing="0"
style="
background:white;
border-radius:10px;
box-shadow:0px 0px 12px #cccccc;
overflow:hidden;
">

<tr>

<td style="
background:#0d6efd;
color:white;
padding:25px;
text-align:center;
">

<h1>📊 Booking Monitoring Report</h1>

<p>Production Monitoring System</p>

</td>

</tr>

<tr>

<td style="padding:30px;">

<h2>📅 Report Information</h2>

<table width="100%" border="0" cellpadding="8">

<tr>
<td width="35%"><b>Report Time</b></td>
<td>{report_time}</td>
</tr>

<tr>
<td><b>Server</b></td>
<td>{server_name}</td>
</tr>

<tr>
<td><b>Tenant</b></td>
<td>{tenant_id}</td>
</tr>

</table>

<hr>

<div style="
background:{status_background};
border-left:6px solid {status_color};
padding:15px;
border-radius:8px;
margin-top:15px;
margin-bottom:20px;
">

<h2 style="color:{status_color};">
{report_status}
</h2>

<p>Dashboard Reachable</p>

</div>
<h2>📌 Today's Booking</h2>

<table width="100%" border="1" cellpadding="10"
       cellspacing="0" style="border-collapse:collapse;text-align:center;">

<tr bgcolor="#eeeeee">
    <th>Successful Bookings</th>
    <th>Failed Bookings</th>
</tr>

<tr>
    <td>{today_success}</td>
    <td>{today_failed}</td>
</tr>

</table>

<hr>
<h2>📊 Booking Comparison</h2>

<table
width="100%"
border="1"
cellpadding="10"
cellspacing="0"
style="
border-collapse:collapse;
text-align:center;
">

<tr bgcolor="#eeeeee">
<th></th>
<th>Yesterday</th>
<th>Last Week</th>
</tr>

<tr>
<td><b>Success</b></td>
<td>{yesterday_success}</td>
<td>{last_week_success}</td>
</tr>

<tr>
<td><b>Failed</b></td>
<td>{yesterday_failed}</td>
<td>{last_week_failed}</td>
</tr>

<tr>
<td><b>Success Rate</b></td>
<td>{yesterday_rate}</td>
<td>{last_week_rate}</td>
</tr>

</table>

<hr>

<h2>Current Status</h2>

<div style="
background:{status_background};
border-left:6px solid {status_color};
padding:20px;
border-radius:8px;
margin-top:15px;
margin-bottom:20px;
">

<h2 style="color:{status_color};margin:0;">
{report_status}
</h2>

<p style="font-size:16px;">
<b>Reason</b>
<br><br>
{report_reason}
</p>

</div>

{alert_section}

<hr>

<h2>📎 Attachments</h2>

<table
width="100%"
border="1"
cellpadding="10"
cellspacing="0"
style="border-collapse:collapse;
">

<tr>
<td>📄 booking_report.csv</td>
<td>Booking Report</td>
</tr>

<tr>
<td>📈 booking_trend.png</td>
<td>Booking Trend Graph</td>
</tr>

</table>

<hr>

<div style="
text-align:center;
color:#777777;
font-size:13px;
padding-top:15px;
">

Generated By

<br><br>

<b>Booking Monitoring Alert v3.2</b>

<br><br>

Python Automation | DevOps | Monitoring

</div>

</td>
</tr>
</table>

</body>
</html>
"""

    return html
