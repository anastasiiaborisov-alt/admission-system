#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from admission_system import AdmissionSystem
import pandas as pd
import argparse

def main():
    parser = argparse.ArgumentParser(description='Система управления конкурсными списками')
    parser.add_argument('--generate', action='store_true', help='Сгенерировать все списки')
    parser.add_argument('--date', type=str, help='Дата в формате ДД.ММ')
    parser.add_argument('--program', type=str, choices=['ПМ', 'ИВТ', 'ИТСС', 'ИБ'], 
                       help='Образовательная программа')
    parser.add_argument('--save', action='store_true', help='Сохранить списки в CSV')
    parser.add_argument('--stats', action='store_true', help='Показать статистику')
    
    args = parser.parse_args()
    
    system = AdmissionSystem()
    
    if args.generate:
        print("Генерация всех списков...")
        system.generate_all_lists()
        print("Генерация завершена!")
        
        if args.save:
            system.save_all_lists()
    
    if args.date and args.program:
        if not system.lists_by_date:
            system.generate_all_lists()
        
        df = system.get_ranking_list(args.date, args.program)
        print(f"\nСписок для {args.program} на {args.date}:")
        print(df.head(20))
        
        passing_score = system.calculate_passing_score(args.date, args.program)
        print(f"\nПроходной балл: {passing_score}")
    
    if args.stats and args.date:
        if not system.lists_by_date:
            system.generate_all_lists()
        
        stats = system.get_statistics(args.date)
        print(f"\nСтатистика на {args.date}:")
        for program, data in stats.items():
            print(f"{program}:")
            print(f"  Всего абитуриентов: {data['total_applicants']}")
            print(f"  С согласием: {data['with_consent']}")
            print(f"  Проходной балл: {data['passing_score']}")
            print(f"  Средний балл: {data['avg_score']:.2f}")

if __name__ == "__main__":
    main()