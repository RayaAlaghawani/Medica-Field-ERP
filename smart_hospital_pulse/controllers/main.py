import json
from odoo import http
from odoo.http import request

class HospitalIotController(http.Controller):

    @http.route('/api/hospital/vitals/update', type='json', auth='public', methods=['POST'], csrf=False)
    def receive_heart_rate(self, **kwargs):
        try:
            # في Odoo 17 المستقبل لـ type='json' يقرأ البيانات مباشرة من request.params
            data = request.params
            
            ticket_id = data.get('ticket_id')
            bpm = data.get('heart_rate')

            # التحقق الهندسي من اكتمال البيانات المرسلة لمنع توقف السيرفر
            if not ticket_id or bpm is None:
                return {'status': 'error', 'message': 'Missing ticket_id or heart_rate'}

            # البحث الآمن في قاعدة البيانات عن التذكرة المعنية وتحديثها
            ticket = request.env['crm.lead'].sudo().browse(int(ticket_id))
            if ticket.exists():
                # تحديث حقل النبض والذي بدوره سيستدعي منطق الـ write() تلقائياً
                ticket.write({'patient_heart_rate': int(bpm)})
                return {'status': 'success', 'message': 'Vitals updated successfully'}
            
            return {'status': 'error', 'message': 'Ticket not found'}
        except Exception as e:
            return {'status': 'error', 'message': str(e)}