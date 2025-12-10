from odoo import api, fields, models, _ 

class costEstimator(models.Model):
    _name = 'stock.cost.estimator'
    _description = 'Cost Estimator'
    
    product_id = fields.Many2one("product.product", string="Product", required=True)
    qty = fields.Float(string="QTY", default = 1.0)
    cost_price = fields.Float(string="Harga", related='product_id.standard_price',readonly=True)
    total_cost = fields.Float(string = "Total Harga", compute = "_compute_total_cost", store=True)
    
    @api.depends('qty', 'cost_price')
    def _compute_total_cost(self):
        for rec in self:
            rec.total_cost = (rec.qty or 0.0) * (rec.cost_price or 0.0)
    
    @api.onchange('product_id')
    def _onchange_product_id(self):
        for rec in self:
            if rec.product_id:
                rec.qty = 1.0