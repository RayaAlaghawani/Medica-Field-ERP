# -*- coding: utf-8 -*-
from odoo import models, fields, api
from odoo.exceptions import ValidationError

class HrEmployee(models.Model):
    _inherit = 'hr.employee'

    user_id = fields.Many2one('res.users', string='Related User', help="User account linked to this employee")
    
    hospital_role = fields.Selection([
        ('doctor', 'Medical Doctor / Physician'),
        ('nurse', 'Nursing Staff'),
        ('paramedic', 'Ambulance Paramedic'),
        ('receptionist', 'Reception & Admissions'),
        ('accountant', 'Financial Accountant'),
        ('admin', 'Hospital Administrator')
    ], string='Hospital Role', required=True, default='receptionist')

    @api.constrains('user_id', 'hospital_role')
    def _check_security_role_consistency(self):
        for employee in self:
            if employee.user_id:
                user = employee.user_id
                # منع الجمع بين صلاحية طبيب ومحاسب لتجنب تعارض الصلاحيات (SoD Violation)
                if employee.hospital_role == 'accountant' and user.has_group('hospital_security.group_hospital_doctor'):
                    raise ValidationError("Security Compliance Error: A user cannot simultaneously hold both Medical Doctor and Financial Accountant roles (SoD Violation).")