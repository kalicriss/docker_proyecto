from odoo import models, fields, api

class HolaMundo(models.Model):
    _name = 'hola.mundo'
    _description = 'Modelo Hola Mundo'
    _inherit = ['mail.thread', 'mail.activity.mixin']  # ← AGREGAR ESTA LÍNEA

    name = fields.Char(string='Nombre', required=True, tracking=True)
    mensaje = fields.Text(string='Mensaje', tracking=True)
    fecha_creacion = fields.Datetime(string='Fecha de Creación', default=fields.Datetime.now)
    activo = fields.Boolean(string='Activo', default=True, tracking=True)

    @api.model
    def crear_registro_automatico(self):
        """Método para crear un registro automáticamente"""
        return self.create({
            'name': 'Registro Automático',
            'mensaje': '¡Hola Mundo desde Odoo 17!',
            'activo': True
        })

    def mostrar_mensaje(self):
        """Método para mostrar un mensaje"""
        return {
            'type': 'ir.actions.act_window',
            'name': 'Mensaje Hola Mundo',
            'res_model': 'hola.mundo',
            'view_mode': 'form',
            'target': 'new',
            'res_id': self.id,
        }