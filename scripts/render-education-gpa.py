#!/usr/bin/env python3
"""Render public education figures and CSV from the canonical selected content.

Run from any directory: python scripts/render-education-gpa.py
Requires Python 3 and Matplotlib. This generates documentation artifacts only.
It never reads the private transcript, recording or extracted frames.
"""

import csv
import json
from decimal import Decimal
from pathlib import Path

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt


ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / 'content/profile/education.json'
OUTPUT = ROOT / 'docs/content'

COPY = {
    'en': {
        'title': 'Semester GPA alongside work',
        'subtitle': 'Ten final semester results · Fall 2021–Spring 2026 · Kaspi.kz start: April 2024',
        'before': 'Before the semester\nof joining Kaspi.kz',
        'after': 'From the semester\nof joining Kaspi.kz',
        'difference': 'Difference\n(GPA points)',
        'mean_note': 'Unweighted mean · 5 terms',
        'y': 'Semester GPA',
        'autumn': 'Fall', 'spring': 'Spring',
        'legend': '●  Reported semester GPA     – –  Five-term means',
        'avito': 'AUGUST 2023 · AVITO TRAINING',
        'avito_detail': 'Fall 2023 GPA was still 3.59.',
        'kaspi': 'APRIL 2024 · KASPI.KZ',
        'kaspi_detail': 'Work began during Spring 2024.',
        'site': 'AUTUMN 2024 · SITE',
        'site_detail': 'The programme change also overlaps this period.',
        'roles': 'Kaspi roles: Junior ML Engineer, Dec 2024 · Middle ML Engineer, Apr 2025 · Senior ML Engineer, Nov 2025',
        'footer': 'Spring 2026’s 0.00 is confirmed final. Unreported Fall 2026 is excluded. These means are not cumulative GPA.',
        'caution': 'The timing shows an association; it does not establish that work caused the decline.',
    },
    'ru': {
        'title': 'Семестровый GPA и работа',
        'subtitle': 'Десять итоговых семестров · Осень 2021 — весна 2026 · Начало в Kaspi.kz: апрель 2024',
        'before': 'До семестра начала\nработы в Kaspi.kz',
        'after': 'С семестра начала\nработы в Kaspi.kz',
        'difference': 'Разница\n(баллы GPA)',
        'mean_note': 'Простое среднее · 5 семестров',
        'y': 'Семестровый GPA',
        'autumn': 'Осень', 'spring': 'Весна',
        'legend': '●  Указанный семестровый GPA     – –  Средние за пять семестров',
        'avito': 'АВГУСТ 2023 · ОБУЧЕНИЕ В AVITO',
        'avito_detail': 'Осенью 2023 GPA всё ещё составлял 3,59.',
        'kaspi': 'АПРЕЛЬ 2024 · KASPI.KZ',
        'kaspi_detail': 'Начало работы — в весеннем семестре.',
        'site': 'ОСЕНЬ 2024 · SITE',
        'site_detail': 'На этот период также пришлась смена программы.',
        'roles': 'Kaspi: Junior ML Engineer — дек. 2024 · Middle ML Engineer — апр. 2025 · Senior ML Engineer — нояб. 2025',
        'footer': '0,00 за весну 2026 — итоговый результат. Осень 2026 без GPA исключена. Эти средние — не накопленный GPA.',
        'caution': 'Совпадение во времени не доказывает, что причиной снижения стала работа.',
    },
    'kk': {
        'title': 'Семестрлік GPA және жұмыс',
        'subtitle': 'Он семестрдің қорытындысы · 2021 күз — 2026 көктем · Kaspi.kz-тегі жұмыстың басталуы: 2024 жылғы сәуір',
        'before': 'Kaspi.kz-те жұмысқа кіріскен\nсеместрге дейін',
        'after': 'Kaspi.kz-те жұмысқа кіріскен\nсеместрден бастап',
        'difference': 'Айырма\n(GPA баллы)',
        'mean_note': 'Қарапайым орташа · 5 семестр',
        'y': 'Семестрлік GPA',
        'autumn': 'Күз', 'spring': 'Көктем',
        'legend': '●  Көрсетілген семестрлік GPA     – –  Бес семестрдің орташа мәндері',
        'avito': '2023 ТАМЫЗ · AVITO-ДАҒЫ ОҚУ',
        'avito_detail': '2023 жылдың күзінде GPA әлі де 3,59 болды.',
        'kaspi': '2024 СӘУІР · KASPI.KZ',
        'kaspi_detail': 'Жұмыс көктемгі семестрде басталды.',
        'site': '2024 КҮЗ · SITE',
        'site_detail': 'Осы кезеңде оқу бағдарламасы да ауысты.',
        'roles': 'Kaspi: Junior ML Engineer — 12.2024 · Middle ML Engineer — 04.2025 · Senior ML Engineer — 11.2025',
        'footer': '2026 көктемдегі 0,00 — қорытынды нәтиже. GPA жоқ 2026 күз есепке алынбады. Бұл мәндер жинақталған GPA емес.',
        'caution': 'Уақыт бойынша сәйкестік төмендеуге жұмыс себеп болғанын дәлелдемейді.',
    },
}


def number(value, locale):
    result = f'{value:.2f}'
    return result if locale == 'en' else result.replace('.', ',')


def main():
    data = json.loads(DATA_PATH.read_text(encoding='utf-8'))
    all_terms = data['semesterGpas']['terms']
    terms = [term for term in all_terms if term['resultStatus'] == 'final' and term['semesterGpa'] is not None]
    groups = [
        [term for term in terms if term['comparisonPeriod'] == 'before-kaspi-joining-semester'],
        [term for term in terms if term['comparisonPeriod'] == 'from-kaspi-joining-semester'],
    ]
    means = [sum(Decimal(str(t['semesterGpa'])) for t in group) / len(group) for group in groups]
    comparison = data['gpaWorkComparison']
    assert len(terms) == 10 and [len(group) for group in groups] == [5, 5]
    assert means == [Decimal(str(comparison['before']['mean'])), Decimal(str(comparison['fromJoiningTerm']['mean']))]
    assert means[1] - means[0] == Decimal(str(comparison['differenceAfterMinusBefore']))
    assert all_terms[-1]['resultStatus'] == 'unreported' and all_terms[-1]['semesterGpa'] is None
    assert terms[-1]['semesterGpa'] == 0.0 and terms[-1]['termId'] == 'EDU-TERM-2026-SPRING'

    csv_path = OUTPUT / 'education-gpa.csv'
    with csv_path.open('w', encoding='utf-8', newline='') as handle:
        writer = csv.writer(handle)
        writer.writerow(['term_id', 'academic_year', 'season', 'semester_gpa', 'result_status', 'comparison_period', 'term_en', 'term_ru', 'term_kk', 'source_ids'])
        for term in all_terms:
            writer.writerow([term['termId'], term['academicYear'], term['season'], '' if term['semesterGpa'] is None else f'{term["semesterGpa"]:.2f}', term['resultStatus'], term['comparisonPeriod'], term['label']['en'], term['label']['ru'], term['label']['kk'], ';'.join(term['sourceIds'])])

    background, surface = '#0C0E11', '#11151B'
    text_color, muted, amber, mean_color = '#ECEEF2', '#A2A9B4', '#EEA547', '#96BFC9'
    matplotlib.rcParams.update({
        'font.family': 'DejaVu Sans', 'font.size': 10,
        'svg.fonttype': 'none', 'svg.hashsalt': 'swe-education-gpa-v1',
        'axes.unicode_minus': True,
    })
    written = [str(csv_path.relative_to(ROOT))]
    for locale in data['supportedLocales']:
        copy = COPY[locale]
        fig = plt.figure(figsize=(15, 9), facecolor=background)
        fig.text(0.07, 0.953, copy['title'], fontsize=23, weight='bold', color=text_color, va='top')
        fig.text(0.07, 0.904, copy['subtitle'], fontsize=10.5, color=muted, va='top')

        # Summary figures are unweighted term means, never a recomputed cumulative GPA.
        for left, label, value, note in [
            (0.07, copy['before'], means[0], copy['mean_note']),
            (0.39, copy['after'], means[1], copy['mean_note']),
            (0.72, copy['difference'], means[1] - means[0], ''),
        ]:
            fig.text(left, 0.856, label, fontsize=10.5, color=muted, va='top', linespacing=1.25)
            display = number(value, locale).replace('-', '−')
            fig.text(left, 0.801, display, fontsize=27, weight='bold', color=text_color, va='top')
            if note:
                fig.text(left + 0.092, 0.779, note, fontsize=8.5, color=muted, va='center')

        ax = fig.add_axes((0.07, 0.346, 0.89, 0.385), facecolor=surface)
        ax.axvspan(4.5, 9.45, color='#1A242D', alpha=0.85, zorder=0)
        ax.axvline(4.5, color='#7A8792', linewidth=0.9, linestyle=(0, (3, 4)), zorder=1)
        ax.hlines(float(means[0]), -0.2, 4.25, colors=mean_color, linewidth=1.5, linestyles=(0, (5, 4)), zorder=2)
        ax.hlines(float(means[1]), 4.75, 9.2, colors=mean_color, linewidth=1.5, linestyles=(0, (5, 4)), zorder=2)
        ys = [term['semesterGpa'] for term in terms]
        ax.plot(range(len(terms)), ys, color=amber, linewidth=2.1, marker='o', markersize=6, markeredgecolor=background, markeredgewidth=1.2, zorder=4)
        for index, y in enumerate(ys):
            ax.annotate(number(y, locale), (index, y), xytext=(0, 10), textcoords='offset points', ha='center', va='bottom', fontsize=10.5, color=text_color, weight='bold', zorder=5)
        ax.set_xlim(-0.45, 9.45)
        ax.set_ylim(-0.16, 4.48)
        ax.set_yticks([0, 1, 2, 3, 4])
        ax.set_ylabel(copy['y'], color=muted, labelpad=12)
        ax.set_xticks(range(len(terms)))
        ax.set_xticklabels([f'{copy[t["season"]]}\n{t["year"]}' for t in terms], color=text_color, fontsize=9.5, linespacing=1.5)
        ax.tick_params(axis='both', colors=muted, length=0, pad=9)
        ax.grid(axis='y', color='#2B313B', linewidth=0.6, zorder=0)
        ax.set_axisbelow(True)
        for name, spine in ax.spines.items():
            spine.set_visible(name in ('left', 'bottom'))
            spine.set_color('#39424D')

        fig.text(0.07, 0.282, copy['legend'], fontsize=9.5, color=muted)
        for left, title, detail in [
            (0.07, copy['avito'], copy['avito_detail']),
            (0.39, copy['kaspi'], copy['kaspi_detail']),
            (0.72, copy['site'], copy['site_detail']),
        ]:
            fig.text(left, 0.225, title, fontsize=8.4, weight='bold', color=text_color)
            fig.text(left, 0.202, detail, fontsize=8.2, color=muted)
        fig.text(0.07, 0.156, copy['roles'], fontsize=9, color=muted)
        fig.text(0.07, 0.100, copy['footer'], fontsize=9, color=muted)
        fig.text(0.07, 0.065, copy['caution'], fontsize=10, color=text_color)

        png_path = ROOT / data['chart']['png'][locale]
        svg_path = ROOT / data['chart']['svg'][locale]
        fig.savefig(png_path, dpi=170, facecolor=background, metadata={'Title': copy['title'], 'Description': data['chart']['alt'][locale]})
        fig.savefig(svg_path, facecolor=background, metadata={'Title': copy['title'], 'Description': data['chart']['alt'][locale], 'Date': None})
        plt.close(fig)
        written.extend([str(png_path.relative_to(ROOT)), str(svg_path.relative_to(ROOT))])
    print(json.dumps({'written': written, 'finalTerms': len(terms), 'unreportedTerms': len(all_terms) - len(terms), 'beforeMean': str(means[0]), 'fromJoiningTermMean': str(means[1]), 'difference': str(means[1] - means[0])}, ensure_ascii=False))


if __name__ == '__main__':
    main()
