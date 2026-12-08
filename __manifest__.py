{
   'name':'Sales Management',
   'version':'1.0',
   'summary':'Sales Management System',
   'description':'A custom module for managing Sales.',
   'category':'sales',
   'depends':['base'],
   'data': [
    'security/ir.model.access.csv',
    'views/country_views.xml',
    'views/region_views.xml',
    'views/product_category_views.xml',
    'views/uom_views.xml',
    'views/product_views.xml',
    'views/customer_views.xml',
    'data/sequence.xml',
    'views/sales_order_views.xml',

   ],
   'installable':True,
   'application':True,
   'license': 'LGPL-3',
   'author': 'Safa',

}

