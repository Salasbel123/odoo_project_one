from odoo import models,fields

class Property(models.Model):
    _name='property'
    _log_acess=False
    name=fields.Char()
    description=fields.Text()
    Date_availability=fields.Date()
    except_price=fields.Float()
    living_area=fields.Integer()
    garage=fields.Boolean()
    
    
    
    
    
    
    
