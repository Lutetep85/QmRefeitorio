from django.core.management.base import BaseCommand
from refeitorioapp.models import Refeicao
from datetime import time

class Command(BaseCommand):
    help = 'Cria as refeições padrão do sistema'

    def handle(self, *args, **options):
        refeicoes_data = [
            {'tipo': 'CAFE_MANHA', 'horario': time(7, 0)},
            {'tipo': 'LANCHE_MANHA', 'horario': time(10, 0)},
            {'tipo': 'ALMOCO', 'horario': time(12, 0)},
            {'tipo': 'LANCHE_TARDE', 'horario': time(15, 0)},
            {'tipo': 'JANTAR', 'horario': time(18, 0)},
            {'tipo': 'CEIA', 'horario': time(21, 0)},
        ]
        
        criadas = 0
        for data in refeicoes_data:
            refeicao, created = Refeicao.objects.get_or_create(
                tipo=data['tipo'],
                defaults={'horario': data['horario']}
            )
            if created:
                criadas += 1
                self.stdout.write(
                    self.style.SUCCESS(f'Refeição "{refeicao.get_tipo_display()}" criada com sucesso')
                )
            else:
                # Atualiza o horário se necessário
                if refeicao.horario != data['horario']:
                    refeicao.horario = data['horario']
                    refeicao.save()
                    self.stdout.write(
                        self.style.WARNING(f'Refeição "{refeicao.get_tipo_display()}" atualizada')
                    )
                else:
                    self.stdout.write(
                        self.style.WARNING(f'Refeição "{refeicao.get_tipo_display()}" já existe')
                    )
        
        self.stdout.write(
            self.style.SUCCESS(f'{criadas} refeições criadas/atualizadas com sucesso!')
        )