# -*- coding: utf-8 -*-
{
    'name': 'Smart Hospital Security & HR Integration',
    'version': '1.0',
    'summary': 'Role-Based Access Control (RBAC) and HR Alignment for Smart Hospital ERP',
    'category': 'Human Resources/Security',
    'author': 'Raya Alaghawani',
    'depends': ['base', 'hr', 'stock', 'purchase', 'maintenance', 'account', 'project'],
    'data': [
        'security/hospital_security_groups.xml',
        'security/ir.model.access.csv',
        'security/hospital_record_rules.xml',
        'views/hr_employee_views.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}