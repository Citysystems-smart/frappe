import frappe
from frappe.utils.background_jobs import enqueue
from frappe.integrations.doctype.dropbox_settings.dropbox_settings import take_backups_daily


def take_backup_in_cron_jobs():

    frappe.enqueue(take_backups_daily, queue="long")

