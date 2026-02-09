from odoo import models, fields

class Skill(models.Model):
    _name="emt.skill"
    _description="Skill"
    
    name=fields.Char(string="Skill",required=True)