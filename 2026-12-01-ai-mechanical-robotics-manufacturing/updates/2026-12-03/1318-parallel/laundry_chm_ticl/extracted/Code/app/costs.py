"""D14 quantities and explicit design-cost scenarios with local evidence."""
from __future__ import annotations
from html.parser import HTMLParser
import re
from pathlib import Path
from .common import StageError, atomic_json, source_file, write_frame


class TextOnly(HTMLParser):
    def __init__(self):
        super().__init__(); self.parts = []
    def handle_data(self, data):
        self.parts.append(data)


def _text(path):
    if path.suffix.lower() == '.pdf':
        from pypdf import PdfReader
        return [' '.join((p.extract_text() or '').split()) for p in PdfReader(path).pages]
    parser = TextOnly(); parser.feed(path.read_text(encoding='utf-8', errors='replace'))
    return [' '.join(' '.join(parser.parts).split())]


def prep_costs(ctx):
    import pandas as pd
    files = {
        'notice': source_file(ctx, 'D14', '*1031*'),
        'award': source_file(ctx, 'D14', '*1122*'),
        'yixing': source_file(ctx, 'D14', '*Yixing*.pdf'),
        'jiangyin': source_file(ctx, 'D14', '*Jiangyin*.pdf'),
        'palram': source_file(ctx, 'D14', '*Palram*.pdf')
    }
    evidence = []
    texts = {}
    for i, (key, path) in enumerate(files.items()):
        ctx.checkpoint(); texts[key] = _text(path)
        for page, text in enumerate(texts[key], 1):
            if any(w in text for w in ['140', '150', '155', '22050', '22,050', '92.37', '011505002001', 'Solar Transmission', 'Light Transmission']):
                evidence.append(dict(source=key, path=str(path.relative_to(ctx.root)), pdf_page=page if path.suffix.lower()=='.pdf' else None, extracted_text=text))
        ctx.update((i+1)*15, '读取工程数量与成本来源 ' + path.name)
    joined = {k: ''.join(v).replace(',', '').replace('，', '') for k, v in texts.items()}
    # The source lists 140 m and 150 m as separate building items; 290 m is
    # their derived total, not a literal value printed in the source HTML.
    rack_lengths = [float(x) for x in re.findall(r'(\d+(?:\.\d+)?)\s*延米', joined['notice'])]
    total_length = sum(rack_lengths)
    required = [('award','22050'), ('jiangyin','92.37')]
    missing = [key + ':' + number for key, number in required if number not in joined[key]]
    if abs(total_length - 290.) > 1e-6:
        missing.append('notice:140m+150m工程量')
    if missing:
        raise StageError('成本原件未读出已知关键数值，请检查对应原文件：' + ', '.join(missing))
    fields = {
        'rack_CNY_per_m': dict(value=22050/total_length, source='CCZU2024 notice+award', scope='140m+150m晾杆配套155个混凝土基础的成交总价折算，含原项目基础与安装', price_year=2024, kind='observed_project_average'),
        'base_CNY_each': dict(value=0, source='included in rack project average', scope='基础已计入项目平均米价，避免重复计价', price_year=2024, kind='included'),
        'canopy_CNY_per_m2': dict(value=92.37, source='Jiangyin PDF p119', scope='既有阳光板屋面更换的面板与安装单价', price_year=2023, kind='observed_replacement_unit_price'),
        'canopy_support_CNY_per_m': dict(value=22050/total_length, source='CCZU2024 installed-member analogue', scope='新雨棚另计几何长度的立柱/梁构件设计情景，以已安装杆件平均价作类比；非实测新雨棚报价', price_year=2024, kind='design_scenario'),
        'side_CNY_per_m2': dict(value=92.37, source='Jiangyin panel analogue', scope='侧面构件按面板面积的设计情景，非实测侧板报价', price_year=2023, kind='design_scenario'),
        'fixed_site_CNY': dict(value=0, source='existing communal land', scope='既有公共空间改造方案不计新征地', price_year=None, kind='design_scenario'),
        'rack_component_low_CNY_per_m': dict(value=35, source='Yixing PDF p6 item011505002001', scope='DN32x2mm晾衣架分项，含支架和预埋件，用于构造口径敏感性', price_year=2025, kind='observed_item_price')
    }
    fields['_metadata'] = dict(price_basis='各来源原价，未假设自动折算为同年市场报价', contingency_factors=[0.8,1.0,1.2,1.5],
                               rack_item_lengths_m=rack_lengths, rack_total_length_m=total_length,
                               canopy_support_rule='面板、支撑立柱及梁分开按几何工程量计价；含安装类比价不重复另加基础',
                               sources={k:str(p.relative_to(ctx.root)) for k,p in files.items()})
    atomic_json(ctx.out / 'clean/materials/facility_costs.json', fields)
    write_frame(pd.DataFrame(evidence), ctx.out / 'clean/materials/cost_source_excerpts.parquet')
    write_frame(pd.DataFrame([dict(parameter=k, **v) for k,v in fields.items() if not k.startswith('_')]), ctx.out / 'clean/materials/facility_costs.csv')
    ctx.artifact(ctx.out / 'clean/materials/facility_costs.csv')
    ctx.update(100, '成本原件、工程量口径和设计情景已分别入库')


def register_steps():
    return [dict(id='prep_costs', title='工程成本与材料来源整理', phase=1, handler=prep_costs,
                 depends=['prep_inventory'], outputs=['clean/materials/facility_costs.json','clean/materials/facility_costs.csv','clean/materials/cost_source_excerpts.parquet'])]
