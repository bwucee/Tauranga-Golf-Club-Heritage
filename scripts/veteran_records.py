"""Hartley’s veteran office-holder registers, kept distinct from Mowat’s account."""
import json
from html import escape as e


def build_veteran_records(root, page, heading):
    data = json.loads((root / 'content/veteran-records.json').read_text())
    pdf = data['pdf']

    def source(n, label=None):
        return f'<a href="{pdf}#page={n}">{e(label or "Hartley, PDF p. " + str(n))}</a>'

    def cell(value):
        if isinstance(value, list):
            value = '; '.join(value)
        return e(value) if value else '—'

    def table(rows, fields, group):
        labels = {'president': 'President', 'vice_president': 'Vice-president',
                  'secretary': 'Secretary', 'treasurer': 'Treasurer',
                  'committee': 'Committee members', 'bop_delegate': 'BOP Vets delegate',
                  'other': 'Other roles'}
        table_class = 'heritage-table veteran-table' + (' veteran-table-wide' if len(fields) > 3 else '')
        html = f'<div class="heritage-table-wrap"><table class="{table_class}"><thead><tr><th scope="col">Year / source</th>'
        html += ''.join(f'<th scope="col">{labels[key]}</th>' for key in fields)
        html += '</tr></thead><tbody>'
        for row in rows:
            html += f'<tr id="{group}-{row["year"]}"><th scope="row">{row["year"]}<br><small>{source(row["pdf_page"], "PDF p. " + str(row["pdf_page"]))}</small></th>'
            html += ''.join(f'<td>{cell(row.get(key))}</td>' for key in fields) + '</tr>'
        return html + '</tbody></table></div>'

    body = heading('VETERANS GOLF · HISTORICAL RECORDS', 'The Veterans’ societies',
                   'Additional history and annual office-holder records from Deidre Hartley’s compilation, alongside the established account in Pars from the Past.')
    body += '<div class="reader-tools"><a href="#men">Men’s Veterans</a><a href="#men-officers">1953–1973 officers</a><a href="#men-committees">1974–2000 committees</a><a href="#women">Lady Vets 1987–2000</a><a href="#source-notes">Source differences</a></div>'
    body += '<section id="men"><div class="section-head"><h2>Men’s Veterans / Senior Men</h2></div><div class="prose">'
    body += '<p>Hartley draws on the 1977 silver jubilee history researched by K. C. McIntyre and G. A. Sanders. She records that the Veterans had two historical volumes in their trophy cabinet when she compiled her history. In 1993, president Bernie Baker began the committee record, with Peter Steward contributing calligraphy and photographs. These records are worth locating and preserving. ' + source(99) + ' · <a href="book-page-127.html">Pars, p. 127</a>.</p>'
    body += '<h3>Recognising age and achievement</h3><p>In 1987 Peter Steward proposed replacing the cash award for active Veterans reaching 80 with a pewter tankard, presented on their birthday. The compilation says that about three awards were made annually at the time. Hartley also records the honour board for golfers who had shot their age or better: the names then included Bob Allen, Derek Barnes, Matt Beros, Sid Carswell, Dick Connor, Pat Kendall, George Riley and Clive Sheerin. ' + source(101) + ' · ' + source(102) + '.</p>'
    body += '<h3>Contributions to the club and district</h3><p>Hartley records a $10,000 gift from Noel Payne’s estate to the Club Trust. She also recalls the distinctive five-day tournament format developed by Noel Payne and Alex Gallagher, particularly the prompt production of the first-day matchplay draw. The BOP Vets delegate records below show regional involvement from at least 1983; Hartley names Harry Glazebrook, Peter Wilson and Bernie Child as regional presidents. ' + source(101) + ' · ' + source(102) + '.</p>'
    body += '<p>For the wider history and competition records, see <a href="veterans-beginnings.html">the beginnings of the Veterans’ Society</a>, <a href="veterans-service.html">the projects behind the pleasure</a> and <a href="book-09.html">the complete chapter in Pars from the Past</a>. The <a href="trophies.html">trophy register</a> retains the separately supplied competition records.</p></div>'
    body += '<h3 id="men-officers">Presidents and secretaries, 1953–1973</h3><p>The first part of Hartley’s register records the president and secretary for each year. ' + source(103, 'Original list (printed p. 93)') + '.</p>'
    body += table(data['men_early'], ['president', 'secretary'], 'men')
    body += '<h3 id="men-committees">Committees and district representation, 1974–2000</h3><p>The later register includes committee members and, from 1983, district representation. Scroll the table horizontally on smaller screens. ' + source(103, 'Printed p. 93') + ' · ' + source(104, 'printed p. 94') + '.</p>'
    body += table(data['men_committees'], ['president', 'vice_president', 'secretary', 'treasurer', 'committee', 'bop_delegate', 'other'], 'men') + '</section>'
    body += '<section id="women"><div class="section-head"><h2>Lady Vets Society</h2></div><div class="prose"><h3>How the group began in 1987</h3>'
    body += '<p>Hartley records a request dated 22 March 1987 to establish a Lady Veterans section within the club, asking for the first Monday of each month. Approval followed on 1 May, with the third Monday set aside instead. Jean Kerr was the interim secretary. The proposed programme was a 10 am Stableford competition for full playing members of Tauranga Golf Club; the $1 entry fee covered golf balls for prizes, with dates confirmed annually by the Executive.</p>'
    body += '<p>The compilation identifies Phyl Carter as president for 1987, Jean Kerr as secretary and M. Calver, H. Casey, J. Stanford and R. West as committee members. It proposes an AGM on 16 November 1987; the later published history identifies November 1988 as the inaugural formal AGM at which Marg Calver was elected. Both accounts agree the group was launched in 1987. The original minutes are needed to establish whether the proposed 1987 meeting occurred. ' + source(123) + ' · <a href="book-page-135.html">Pars, p. 135</a>.</p>'
    body += '<p>For the subsequent story of interclub visits, trips, competitions and fundraising, see <a href="women-veterans.html">the women veterans find their own rhythm</a> and <a href="book-10.html">the original book chapter</a>.</p></div>'
    body += '<h3 id="women-committees">Office holders and committees, 1987–2000</h3><p>' + source(123, 'Original list (printed p. 113)') + '.</p>'
    body += table(data['ladies_committees'], ['president', 'vice_president', 'secretary', 'treasurer', 'committee', 'other'], 'women') + '</section>'
    body += '<section id="source-notes"><div class="section-head"><h2>Sources and differences to check</h2></div><div class="prose">'
    body += '<p>The annual registers reproduce the roles and year labels as shown in Hartley’s scanned compilation. Initials, surnames and paired names are retained, punctuation and spacing are standardised, and honorifics in the Lady Vets list are omitted. Visible spelling variants such as Carswel/Carswll/Caswell/Carswell, Wiggons/Wiggens/Wiggins and Steward/Stewart are not assumed to be separate people or silently resolved. A dash means no name was recorded in that field, not necessarily that the role was vacant.</p>'
    body += '<ul><li><strong>1959 national championship:</strong> Hartley and <em>Pars</em>, p. 120 identify W. J. (Billy) Castell as winner; <em>Pars</em>, p. 121 names E. S. Toogood with Frank Macklow runner-up. This is an inconsistency in the published history itself, requiring a contemporary result. ' + source(100) + ' · <a href="book-page-120.html">Pars, p. 120</a> · <a href="book-page-121.html">Pars, p. 121</a>.</li>'
    body += '<li><strong>District society:</strong> Hartley’s narrative gives 1997 as the year of initiation of the BOP/TV Veterans society, but her annual lists include a regional president and delegate in 1983, and another president in 1989. The date is not treated as established. ' + source(101) + ' · ' + source(103) + ' · ' + source(104) + '.</li>'
    body += '<li><strong>Presidents:</strong> Hartley’s lists and the later book’s summary have some differences in names, initials and year labels. For example, Hartley lists N. Payne in 1987 (supported by <em>Pars</em>, p. 128), B. Vinnicombe in 1990, and T. Otway in 1997; the roll on p. 297 gives E. Otway, W. Vinnecombe and E. Otway respectively. For the Lady Vets, Hartley records T. Congreve in 1998 and F. Horan in 2000, while the book roll gives different term boundaries. The original minute books should be checked before merging the lists. ' + source(104) + ' · ' + source(123) + ' · <a href="book-page-297.html">Pars, p. 297</a> · <a href="book-page-298.html">p. 298</a>.</li></ul>'
    body += '<p>Hartley’s register ends in 2000. <a href="book-page-297.html">The later published presidents’ rolls</a> continue through 2014. Further committee and competition records can be added when supported by minutes, annual reports, honours boards or other dated evidence.</p>'
    body += '<p class="source">Source: <em>The Tauranga Golf Course 1904–2001</em>, compiled by Deidre Hartley, sections “The Tauranga Veteran Golfers Society” (printed pp. 89–94; PDF pp. 99–104) and “Lady Vets Society” (printed p. 113; PDF p. 123). Transcribed against the scans, 21 December 2026. <a href="archive.html">Complete source collection →</a></p></div></section>'
    page('veteran-records.html', 'Veterans golf — historical records', body)


def veteran_search_records(data):
    """Index annual records by their actual row anchors, with all recorded names."""
    yield ('Veterans golf — historical records', 'veteran-records.html',
           'Hartley Tauranga Veteran Golfers Society Senior Men Lady Vets women veterans 1953–2000 1987–2000 age achievement pewter tankard Noel Payne Jean Kerr Phyl Carter BOP Vets committee office holders', 'Veterans history')
    fields = (('president', 'President'), ('vice_president', 'Vice-president'),
              ('secretary', 'Secretary'), ('treasurer', 'Treasurer'),
              ('committee', 'Committee'), ('bop_delegate', 'BOP Vets delegate'), ('other', 'Other roles'))
    for key, group, label in (
            ('men_early', 'men', 'Veteran men'),
            ('men_committees', 'men', 'Veteran men'),
            ('ladies_committees', 'women', 'Lady Vets')):
        for row in data[key]:
            parts = [label, str(row['year'])]
            for field, role in fields:
                value = row.get(field)
                if value:
                    parts.append(role + ': ' + ('; '.join(value) if isinstance(value, list) else value))
            parts.append('Hartley, PDF p. ' + str(row['pdf_page']))
            yield (f'{label} · {row["year"]}', f'veteran-records.html#{group}-{row["year"]}',
                   '. '.join(parts), 'Veterans register')
