from odoo import models,fields

class Customer(models.Model):
   _name='sales.customer'
   _description='Customer'

   code=fields.Char(string='Code',required=True)
   name=fields.Char(string='Name',required=True)
   contact=fields.Char(string='Contact Person')
   vat_num=fields.Char(string='VAT_RegNum')
   address1=fields.Char(string='Adress_1')
   address2=fields.Char(string='Adress_2')
   mobile=fields.Char(string='Mobile')
   region_id=fields.Many2one('sales.region',string='Region')
   country_id=fields.Many2one('sales.country',string='Country')
   credit_limit=fields.Float(string='Credit Limit')