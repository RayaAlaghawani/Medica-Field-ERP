{
    'name': 'Smart Hospital Pulse (Project Pulse)',
    'version': '1.0',
    'category': 'Healthcare/IoT',
    'summary': 'Simulated IoT Triage Engine for Heart Rate Monitoring',
    
    # 🌟 هنا التعديل: أضفنا 'hr_recruitment' عشان النظام يعرف يقرأ جداول الأطباء
    'depends': ['base', 'mail', 'crm', 'hr_recruitment'], 
    
    'data': [
        'views/crm_triage_views.xml',
    ],
    'installable': True,
    'application': True,
}