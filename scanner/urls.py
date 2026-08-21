from django.urls import path
from .views import home, student_login, student_signup, student_dashboard, ats_result, download_report,scan_history

urlpatterns = [
    path("", home, name="home"),
    path("student-login/", student_login, name="student_login"),
    path("student-signup/", student_signup, name="student_signup"),
    path("student-dashboard/", student_dashboard, name="student_dashboard"),
    path("ats-result/", ats_result, name="ats_result"),

    path("download-report/", download_report, name="download_report"),
    path("scan-history/", scan_history, name="scan_history"),
]