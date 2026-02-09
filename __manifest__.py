{
    "name": "Emt",
    "version": "1.0",
    
    "description": "Training module for Odoo 18 (Emt)",
    "author": "Salsabel Oqbah",

    "category": "Training",
    "depends": ["base"],
    "data": [
        "security/ir.model.access.csv",
        "views/emp_emt_view.xml",
        "views/dept_emt_view.xml",
    ],
    "application": True,
    "installable": True,
   
}
