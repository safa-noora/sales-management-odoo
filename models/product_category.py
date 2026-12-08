from odoo import models,fields

class Productcategory(models.Model):
   _name='sales.product.category'
   _description='Product Category'
   _rec_name='description'

   code=fields.Char(string='Code',required=True)
   description=fields.Char(string='Description',required=True)
   active=fields.Boolean()

