from odoo import models,fields

class Country(models.Model):
   _name='sales.country'
   _description='country'
   _rec_name='description'

   code=fields.Char(string='Code',required=True)
   description=fields.Char(string='Description',required=True)