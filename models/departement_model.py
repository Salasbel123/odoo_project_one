from odoo import models, fields

class Department(models.Model):
    _name="emt.department"
    _description="Department"
    
    name=fields.Char(
        string="Department Name",
        required=True,
        default=lambda self: self.env.context.get('default_name', ''))
    
    employee_ids =fields.One2many(
        'emt.employee',
        'department_id',
        string="Employees"
    )