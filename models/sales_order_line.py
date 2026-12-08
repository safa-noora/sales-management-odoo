from odoo import models,fields,api
from odoo.exceptions import ValidationError

class SalesOrderLine(models.Model):
   _name='sales.order.line'
   _description='Sales Order Line'

   order_id=fields.Many2one('sales.order',string='Order',required=True)
   product_id=fields.Many2one('sales.product',string='Product',required=True)
   quantity=fields.Float(required=True,default=1.0,string='Quantity')
   price_unit=fields.Float(required=True,string='Unit Price')
   price_subtotal=fields.Float(string='Subtotal',compute='_compute_price_subtotal',store=True)
   @api.depends('quantity','price_unit')
   def _compute_price_subtotal(self):
       for record in self:
           record.price_subtotal=record.quantity*record.price_unit
   @api.onchange('product_id')
   def _onchange_product_id(self):
       for record in self:
           if record.product_id:  
               record.price_unit=record.product_id.price
           else:
               record.price_unit=0.0
   @api.constrains('quantity','price_unit')
   def _check_quantity_and_price(self):
       for record in self:
           if record.quantity<=0:
               raise ValidationError("Quantity must be greater than zero")
           if record.price_unit<0:
               raise ValidationError("Unit price cannot be negative")
           

