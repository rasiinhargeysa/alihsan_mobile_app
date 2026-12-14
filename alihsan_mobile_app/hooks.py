from . import __version__ as app_version

app_name = "alihsan_mobile_app"
app_title = "Alihsan Mobile App"
app_publisher = "Axmed Najad"
app_description = "Alihsan Mobile App"
app_email = "rasiintech@gmail.com"
app_license = "MIT"

# Includes in <head>
# ------------------

# app_include_js = [
#     "/assets/alihsan_mobile_app/js/patient_feedback_sidebar.js"
# ]

# include js, css files in header of desk.html
# app_include_css = "/assets/alihsan_mobile_app/css/alihsan_mobile_app.css"
# app_include_js = "/assets/alihsan_mobile_app/js/alihsan_mobile_app.js"

# include js, css files in header of web template
# web_include_css = "/assets/alihsan_mobile_app/css/alihsan_mobile_app.css"
# web_include_js = "/assets/alihsan_mobile_app/js/alihsan_mobile_app.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "alihsan_mobile_app/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
#	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
#	"methods": "alihsan_mobile_app.utils.jinja_methods",
#	"filters": "alihsan_mobile_app.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "alihsan_mobile_app.install.before_install"
# after_install = "alihsan_mobile_app.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "alihsan_mobile_app.uninstall.before_uninstall"
# after_uninstall = "alihsan_mobile_app.uninstall.after_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "alihsan_mobile_app.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
#	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
#	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
#	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
#	"*": {
#		"on_update": "method",
#		"on_cancel": "method",
#		"on_trash": "method"
#	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
#	"all": [
#		"alihsan_mobile_app.tasks.all"
#	],
#	"daily": [
#		"alihsan_mobile_app.tasks.daily"
#	],
#	"hourly": [
#		"alihsan_mobile_app.tasks.hourly"
#	],
#	"weekly": [
#		"alihsan_mobile_app.tasks.weekly"
#	],
#	"monthly": [
#		"alihsan_mobile_app.tasks.monthly"
#	],
# }

# Testing
# -------

# before_tests = "alihsan_mobile_app.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
#	"frappe.desk.doctype.event.event.get_events": "alihsan_mobile_app.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
#	"Task": "alihsan_mobile_app.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["alihsan_mobile_app.utils.before_request"]
# after_request = ["alihsan_mobile_app.utils.after_request"]

# Job Events
# ----------
# before_job = ["alihsan_mobile_app.utils.before_job"]
# after_job = ["alihsan_mobile_app.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
#	{
#		"doctype": "{doctype_1}",
#		"filter_by": "{filter_by}",
#		"redact_fields": ["{field_1}", "{field_2}"],
#		"partial": 1,
#	},
#	{
#		"doctype": "{doctype_2}",
#		"filter_by": "{filter_by}",
#		"partial": 1,
#	},
#	{
#		"doctype": "{doctype_3}",
#		"strict": False,
#	},
#	{
#		"doctype": "{doctype_4}"
#	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
#	"alihsan_mobile_app.auth.validate"
# ]


fixtures = [
    {
        "doctype": "Custom Field",
        "filters": [["module", "=", "Alihsan Mobile App"]]
    }
]