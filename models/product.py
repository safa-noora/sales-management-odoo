from odoo import models,fields

class Product(models.Model):
   _name='sales.product'
   _description='Product'
   _rec_name='name'

   code=fields.Char(string='Code',required=True)
   name=fields.Char(string='Name',required=True)
   category_id=fields.Many2one('sales.product.category')
   uom_id=fields.Many2one('sales.uom',string='UOM')
   vat=fields.Float(string='VAT %')
   price=fields.Float()
   active=fields.Boolean()