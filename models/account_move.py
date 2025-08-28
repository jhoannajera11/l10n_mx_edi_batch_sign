import json
from odoo import models

class AccountMove(models.Model):
    _inherit = 'account.move'

    def action_timbrar_masivamente_sin_enviar(self):
        """
        Esta función crea y ejecuta el asistente de envío para un lote de facturas,
        configurándolo para procesar únicamente el CFDI sin enviar correos.
        """
        # Creamos el asistente en el contexto de las facturas seleccionadas ('self')
        wizard = self.env['account.move.send.wizard'].with_context(
            active_ids=self.ids,
            active_model='account.move',
            active_id=self[0].id if self else None
        ).create({})

        # Configuramos las opciones del CFDI
        if wizard.extra_edi_checkboxes:
            edi_options = json.loads(wizard.extra_edi_checkboxes)
            for option in edi_options:
                if option.get('code') == 'l10n_mx_edi':
                    option['selected'] = True
            wizard.extra_edi_checkboxes = json.dumps(edi_options)

        # Configuramos las opciones de envío (desactivamos el correo)
        if wizard.sending_method_checkboxes:
            sending_options = json.loads(wizard.sending_method_checkboxes)
            for option in sending_options:
                if option.get('code') == 'email':
                    option['selected'] = False
            wizard.sending_method_checkboxes = json.dumps(sending_options)

        # Ejecutamos la acción del asistente
        return wizard.action_send_and_print()