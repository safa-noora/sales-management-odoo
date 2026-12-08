from odoo import models,fields

class Uom(models.Model):
   _name='sales.uom'
   _description='UOM'
   _rec_name='description'

   code=fields.Char(string='Code',required=True)
   description=fields.Char(string='Description',required=True)
