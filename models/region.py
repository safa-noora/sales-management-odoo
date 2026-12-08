from odoo import models,fields
class Region(models.Model):
   _name='sales.region'
   _description='region'
   _rec_name='description'

   code=fields.Char(string="Code",required=True)
   description=fields.Char(string="Description" ,required=True)
   country_id=fields.Many2one('sales.country',string='Country',required=True)