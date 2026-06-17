from odoo import models, fields, api
from odoo.exceptions import ValidationError
from datetime import date

# 1. كود الـ CRM (للمرضى وأجهزة الـ IoT)
class CrmLeadPulse(models.Model):
    _inherit = 'crm.lead'

    patient_heart_rate = fields.Integer(string='Patient Heart Rate (BPM)', default=70)
    is_critical_iot_alert = fields.Boolean(string='Critical Vitals Detected', default=False)

    def write(self, vals):
        if 'patient_heart_rate' in vals:
            bpm = vals['patient_heart_rate']
            # فحص حالة الخطر
            if bpm > 140 or bpm < 40:
                vals['is_critical_iot_alert'] = True
                vals['priority'] = '3'  # ترقية الحالة تلقائياً
                
                for record in self:
                    record.message_post(
                        body="SYSTEM OVERRIDE: CRITICAL VITALS DETECTED.",
                        subtype_xmlid="mail.mt_note"
                    )
        return super(CrmLeadPulse, self).write(vals)

# 2. كود الـ HR (للأطباء ورخصهم - تمت إضافته هنا)
class HrApplicantDoctor(models.Model):
    _inherit = 'hr.applicant'

    doctor_license_number = fields.Char(string="Medical License Number", required=True)
    license_expiration_date = fields.Date(string="License Expiration Date", required=True)

    @api.constrains('license_expiration_date')
    def _check_license_validity(self):
        for record in self:
            if record.license_expiration_date and record.license_expiration_date < date.today():
                raise ValidationError("🚨 خطأ أمني: رخصة الطبيب منتهية الصلاحية!")