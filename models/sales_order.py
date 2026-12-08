from odoo import models, fields, api
from odoo.exceptions import UserError

class SalesOrder(models.Model):
   _name='sales.order'
   _description='Sales Order'

   name = fields.Char(string='Order Reference', readonly=True, copy=False)
   partner_id=fields.Many2one('sales.customer',string='Customer',required=True)
   order_date=fields.Date(string='Date',required=True)
   order_line_ids=fields.One2many('sales.order.line','order_id')
   amount_total=fields.Float(string='Total amount',compute='_compute_amount_total',store=True)
   status=fields.Selection([('draft','Draft'),('confirmed','Confirmed'),('cancelled','Cancelled')],string='Status',default='draft')
   @api.depends('order_line_ids.price_subtotal')
   def _compute_amount_total(self):
       for record in self:
           record.amount_total = sum(line.price_subtotal for line in record.order_line_ids)
   @api.model_create_multi
   def create(self, vals_list):
       for vals in vals_list:
           vals['name'] = self.env['ir.sequence'].next_by_code('sales.order') or 'New'

       return super().create(vals_list)
   def action_confirm(self):
       for record in self:
           if not record.order_line_ids:
               raise UserError("At least One product is required to Confirm a SO")
           
           record.status = 'confirmed'
   def action_cancel(self):
       for record in self:
           record.status = 'cancelled'
   def write(self,vals):
       allowed_transitions = {
        'draft': ['confirmed', 'cancelled'],
        'confirmed': ['cancelled'],
        'cancelled': []
       }
       for record in self:
           if record.status!='draft' and set(vals.keys())!={'status'}:
               raise UserError("Can't edit a SO in confirmed or cancelled stage")
  
       for record in self:
           if 'status' in vals :
               if vals.get('status') not in allowed_transitions[record.status]:
                   raise UserError("Status transition not allowed")
       return super().write(vals)









