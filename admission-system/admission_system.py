import pandas as pd
import numpy as np
import random
from typing import Dict, List, Set, Tuple
from collections import defaultdict

class Applicant:
    def __init__(self, applicant_id: int):
        self.id = applicant_id
        self.consent = False
        self.priorities = {}
        self.scores = {
            'physics_ict': random.randint(40, 100),
            'russian': random.randint(40, 100),
            'math': random.randint(40, 100),
            'achievements': random.randint(0, 10)
        }
        self.total_score = sum(self.scores.values())
    
    def set_priority(self, program: str, priority: int):
        self.priorities[program] = priority
    
    def set_consent(self, consent: bool):
        self.consent = consent
    
    def to_dict(self, program: str):
        return {
            'ID': self.id,
            'Согласие': self.consent,
            'Приоритет': self.priorities.get(program, 0),
            'Физика_ИКТ': self.scores['physics_ict'],
            'Русский_язык': self.scores['russian'],
            'Математика': self.scores['math'],
            'Достижения': self.scores['achievements'],
            'Сумма': self.total_score
        }

class AdmissionSystem:
    def __init__(self):
        self.programs = ['ПМ', 'ИВТ', 'ИТСС', 'ИБ']
        self.places = {'ПМ': 40, 'ИВТ': 50, 'ИТСС': 30, 'ИБ': 20}
        self.dates = ['01.08', '02.08', '03.08', '04.08']
        
        self.applicants_counts = {
            '01.08': {'ПМ': 60, 'ИВТ': 100, 'ИТСС': 50, 'ИБ': 70},
            '02.08': {'ПМ': 380, 'ИВТ': 370, 'ИТСС': 350, 'ИБ': 260},
            '03.08': {'ПМ': 1000, 'ИВТ': 1150, 'ИТСС': 1050, 'ИБ': 800},
            '04.08': {'ПМ': 1240, 'ИВТ': 1390, 'ИТСС': 1240, 'ИБ': 1190}
        }
        
        self.pair_intersections = {
            '01.08': {'ПМ-ИВТ': 22, 'ПМ-ИТСС': 17, 'ПМ-ИБ': 20,
                     'ИВТ-ИТСС': 19, 'ИВТ-ИБ': 22, 'ИТСС-ИБ': 17},
            '02.08': {'ПМ-ИВТ': 190, 'ПМ-ИТСС': 190, 'ПМ-ИБ': 150,
                     'ИВТ-ИТСС': 190, 'ИВТ-ИБ': 140, 'ИТСС-ИБ': 120},
            '03.08': {'ПМ-ИВТ': 760, 'ПМ-ИТСС': 600, 'ПМ-ИБ': 410,
                     'ИВТ-ИТСС': 750, 'ИВТ-ИБ': 460, 'ИТСС-ИБ': 500},
            '04.08': {'ПМ-ИВТ': 1090, 'ПМ-ИТСС': 1110, 'ПМ-ИБ': 1070,
                     'ИВТ-ИТСС': 1050, 'ИВТ-ИБ': 1040, 'ИТСС-ИБ': 1090}
        }
        
        self.multiple_intersections = {
            '01.08': {'ПМ-ИВТ-ИТСС': 5, 'ПМ-ИВТ-ИБ': 5,
                     'ИВТ-ИТСС-ИБ': 5, 'ПМ-ИТСС-ИБ': 5,
                     'ПМ-ИВТ-ИТСС-ИБ': 3},
            '02.08': {'ПМ-ИВТ-ИТСС': 70, 'ПМ-ИВТ-ИБ': 70,
                     'ИВТ-ИТСС-ИБ': 70, 'ПМ-ИТСС-ИБ': 70,
                     'ПМ-ИВТ-ИТСС-ИБ': 50},
            '03.08': {'ПМ-ИВТ-ИТСС': 500, 'ПМ-ИВТ-ИБ': 260,
                     'ИВТ-ИТСС-ИБ': 300, 'ПМ-ИТСС-ИБ': 250,
                     'ПМ-ИВТ-ИТСС-ИБ': 200},
            '04.08': {'ПМ-ИВТ-ИТСС': 1020, 'ПМ-ИВТ-ИБ': 1020,
                     'ИВТ-ИТСС-ИБ': 1000, 'ПМ-ИТСС-ИБ': 1040,
                     'ПМ-ИВТ-ИТСС-ИБ': 1000}
        }
        
        self.all_applicants = {}
        self.lists_by_date = {}
    
    def generate_applicants_for_date(self, date: str):
        applicants = {}
        next_id = 1
        program_applicants = {program: [] for program in self.programs}
        
        all_4_count = self.multiple_intersections[date]['ПМ-ИВТ-ИТСС-ИБ']
        for i in range(all_4_count):
            applicant = Applicant(next_id)
            next_id += 1
            for program in self.programs:
                applicant.set_priority(program, random.randint(1, 4))
            applicants[applicant.id] = applicant
            for program in self.programs:
                program_applicants[program].append(applicant.id)
        
        triple_combinations = [
            ('ПМ', 'ИВТ', 'ИТСС'), ('ПМ', 'ИВТ', 'ИБ'),
            ('ИВТ', 'ИТСС', 'ИБ'), ('ПМ', 'ИТСС', 'ИБ')
        ]
        
        for combo in triple_combinations:
            key = '-'.join(combo)
            count = self.multiple_intersections[date][key]
            actual_count = count - all_4_count
            
            for i in range(actual_count):
                applicant = Applicant(next_id)
                next_id += 1
                for program in combo:
                    applicant.set_priority(program, random.randint(1, 4))
                applicants[applicant.id] = applicant
                for program in combo:
                    program_applicants[program].append(applicant.id)
        
        for pair_key, count in self.pair_intersections[date].items():
            p1, p2 = pair_key.split('-')
            existing_count = 0
            for applicant_id in applicants:
                applicant = applicants[applicant_id]
                if p1 in applicant.priorities and p2 in applicant.priorities:
                    existing_count += 1
            
            actual_count = count - existing_count
            
            for i in range(actual_count):
                applicant = Applicant(next_id)
                next_id += 1
                applicant.set_priority(p1, random.randint(1, 4))
                applicant.set_priority(p2, random.randint(1, 4))
                applicants[applicant.id] = applicant
                program_applicants[p1].append(applicant.id)
                program_applicants[p2].append(applicant.id)
        
        for program in self.programs:
            current_count = len(program_applicants[program])
            target_count = self.applicants_counts[date][program]
            needed = target_count - current_count
            
            for i in range(needed):
                applicant = Applicant(next_id)
                next_id += 1
                applicant.set_priority(program, random.randint(1, 4))
                applicants[applicant.id] = applicant
                program_applicants[program].append(applicant.id)
        
        if date == '04.08':
            for program in self.programs:
                program_ids = program_applicants[program]
                min_consents = int(self.places[program] * 1.2)
                consent_ids = random.sample(program_ids, min(min_consents, len(program_ids)))
                for app_id in consent_ids:
                    applicants[app_id].set_consent(True)
        
        return applicants, program_applicants
    
    def generate_all_lists(self):
        for i, date in enumerate(self.dates):
            if i == 0:
                applicants, program_applicants = self.generate_applicants_for_date(date)
                self.lists_by_date[date] = {
                    'applicants': applicants,
                    'program_applicants': program_applicants
                }
            else:
                self._update_lists(self.dates[i-1], date)
    
    def _update_lists(self, current_date: str, next_date: str):
        current_applicants = self.lists_by_date[current_date]['applicants']
        next_applicants = {}
        
        for app_id, applicant in current_applicants.items():
            next_applicants[app_id] = Applicant(app_id)
            next_applicants[app_id].__dict__ = applicant.__dict__.copy()
        
        delete_count = int(len(next_applicants) * random.uniform(0.05, 0.10))
        ids_to_delete = random.sample(list(next_applicants.keys()), delete_count)
        for app_id in ids_to_delete:
            del next_applicants[app_id]
        
        add_count = max(int(len(current_applicants) * 0.10), 1)
        max_id = max(next_applicants.keys()) if next_applicants else 0
        
        for i in range(add_count):
            new_id = max_id + i + 1
            applicant = Applicant(new_id)
            num_programs = random.randint(1, 4)
            selected_programs = random.sample(self.programs, num_programs)
            for program in selected_programs:
                applicant.set_priority(program, random.randint(1, 4))
            next_applicants[new_id] = applicant
        
        for app_id in list(next_applicants.keys()):
            if app_id in current_applicants:
                applicant = next_applicants[app_id]
                for key in applicant.scores:
                    change = random.uniform(-0.05, 0.05)
                    new_score = int(applicant.scores[key] * (1 + change))
                    applicant.scores[key] = max(40, min(100, new_score))
                applicant.total_score = sum(applicant.scores.values())
        
        _, program_applicants = self._structure_applicants(next_date, next_applicants)
        
        self.lists_by_date[next_date] = {
            'applicants': next_applicants,
            'program_applicants': program_applicants
        }
    
    def _structure_applicants(self, date: str, applicants):
        program_applicants = {program: [] for program in self.programs}
        
        for app_id, applicant in applicants.items():
            for program in applicant.priorities:
                program_applicants[program].append(app_id)
        
        return applicants, program_applicants
    
    def get_ranking_list(self, date: str, program: str):
        if date not in self.lists_by_date:
            return pd.DataFrame()
        
        program_applicants = self.lists_by_date[date]['program_applicants'][program]
        applicants = self.lists_by_date[date]['applicants']
        
        data = []
        for app_id in program_applicants:
            applicant = applicants[app_id]
            if program in applicant.priorities:
                data.append(applicant.to_dict(program))
        
        df = pd.DataFrame(data)
        df = df.sort_values(['Сумма', 'Приоритет'], ascending=[False, True])
        df['Место'] = range(1, len(df) + 1)
        
        return df
    
    def calculate_passing_score(self, date: str, program: str):
        df = self.get_ranking_list(date, program)
        if len(df) == 0:
            return 0
        
        places = self.places[program]
        if len(df) <= places:
            return df.iloc[-1]['Сумма'] if len(df) > 0 else 0
        
        with_consent = df[df['Согласие'] == True]
        if len(with_consent) >= places:
            return with_consent.iloc[places - 1]['Сумма']
        
        return df.iloc[places - 1]['Сумма']
    
    def save_to_csv(self, date: str, program: str):
        df = self.get_ranking_list(date, program)
        filename = f'список_{program}_{date.replace(".", "_")}.csv'
        df.to_csv(filename, index=False, encoding='utf-8-sig')
        print(f"Сохранен: {filename}")
        return filename
    
    def save_all_lists(self):
        for date in self.dates:
            for program in self.programs:
                self.save_to_csv(date, program)
    
    def get_statistics(self, date: str):
        stats = {}
        for program in self.programs:
            df = self.get_ranking_list(date, program)
            stats[program] = {
                'total_applicants': len(df),
                'with_consent': len(df[df['Согласие'] == True]),
                'passing_score': self.calculate_passing_score(date, program),
                'avg_score': df['Сумма'].mean() if len(df) > 0 else 0
            }
        return stats