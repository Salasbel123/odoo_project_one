from odoo import models, fields,api
from odoo.exceptions import ValidationError

class Employee(models.Model):
    _name = "emt.employee"
    _description = "Employee"

    name = fields.Char(string="Name", required=True)
    
    description = fields.Html(
        string="Description",
        sanitize=True,      # تنظيف الكود لمنع إدخال كود ضار
        strip_style=False   # يسمح بالاحتفاظ بتنسيق النص
    )
    
    priority = fields.Selection(
        [('0', 'Low'), ('1', 'Medium'), ('2', 'High')],
        string="Priority",
        default='1',
        help="Set task priority"   # يظهر كشرح عند التمرير على الحقل
    )
    
    photo = fields.Image(string="Employee Photo", max_width=200, max_height=200)
    notes = fields.Text(string="Notes")
    joining_date = fields.Date(string="Joining Date")
    salary = fields.Float(string="Salary")

    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('active', 'Active'),
            ('blocked', 'Blocked'),
        ],
        default='draft'
    )
    active = fields.Boolean(default=True)
    department_id=fields.Many2one(
        'emt.department',
         string="Department"
    )
    skill_ids=fields.Many2many(
        'emt.skill',
        string="Skills"
    )
    
    high_salary=fields.Boolean(
        string="High Salary",
        compute="_comput_high_salary",
        store=True
    )
    
    @api.depends('salary')
    def _comput_high_salary(self):
        for record in self:
            record.high_salary=record.salary>1000
            
    #    Monetary     
    currency_id = fields.Many2one(
        'res.currency',
         string="Currency"
    )   
    amount = fields.Monetary(
    string="Amount",
    currency_field='currency_id'
     )
    
    # Reference
    reference_id = fields.Reference(
    selection=[
        ('res.partner', 'Partner'),
        ('sale.order', 'Sale Order'),
        ('account.move', 'Invoice'),
    ],
    string="Reference"
    )
    
    
    name_seq = fields.Char(
    string="Order Number",
    required=True,
    readonly=True,
    default=lambda self: self.env['ir.sequence'].next_by_code('custom.order')
   )
    
    
    


    @api.constrains('salary')
    def _check_amount(self):
        for record in self:
            if record.amount <= 0:
                raise ValidationError("Salary must be greater than zero")
