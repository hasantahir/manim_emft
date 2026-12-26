#!/usr/bin/env python3
"""Pack the course for Moodle.

    python3 scripts/build-moodle-course.py                       # everything
    python3 scripts/build-moodle-course.py lecture6 tutorial1    # only these sessions

Writes to dist/moodle/:
  ENG3023-course.mbz            a Moodle course backup with all sessions, one section for each
  sessions/06-lecture6.mbz ...  the same, one backup for each session (smaller uploads)
  files/06-lecture6/...         the same items as zips and PDFs, to add or replace one by hand

A .mbz goes in with "Course reuse > Restore" in Moodle 4.5 or later. Nothing is deleted from the course.
Each section holds the interactive slides, their PDF, the handout (with and without answers), the videos
with transcripts, and the live notebook. Files with answers are hidden from students until the lecturer shows them.

Build these first (`make moodle` does it all): the PDFs of the decks, the handouts, the notebooks and the videos.
A missing part stops the script; --partial leaves it out and lists it.
"""
import argparse, hashlib, html, importlib.util, mimetypes, pathlib, re, shutil, subprocess, sys, time, zipfile
from dataclasses import dataclass, field
from xml.sax.saxutils import escape

SLIDES = pathlib.Path(__file__).resolve().parent.parent
REPO = SLIDES.parent
PUBLIC = SLIDES / 'public'
HANDOUTS = REPO / 'handouts'

# The order on the course page, and the videos of each session: (folder, first, last) by number, or a whole folder.
SESSIONS = {
    'lecture1': ('lecture1', 1, 6), 'lecture2': ('part2', 7, 13), 'lecture3': ('part2', 14, 19),
    'lecture4': ('part3', 20, 24), 'lecture5': ('part3', 25, 27), 'lecture6': ('part3', 28, 32),
    'tutorial1': None, 'lecture7': ('part4', 33, 40), 'tutorial3': ('tutorial3', 1, 4),
    'lecture8': ('part5', 41, 49), 'tutorial2': ('part5', 50, 50), 'lecture9': ('part6', 51, 56),
    'lecture10': ('part6', 57, 61), 'tutorial4': ('tutorial4', 1, 4), 'tutorial5': None,
    'tutorial6': ('tutorial6', 1, 4),
}
# The full page of a notebook is listed in the section of its lecture; tutorials reuse it inside their slides.
NOTEBOOKS = {
    'lecture4': ('l4_fdtd_wave', 'A pulse enters a dielectric'),
    'lecture5': ('l5_lossy_wave', 'A plane wave in a lossy medium'),
    'lecture6': ('l6_shielding_budget', 'Shielding of a sheet with a slot'),
    'lecture7': ('l7_laplace_relaxation', "Laplace's equation by finite differences"),
    'lecture8': ('l8_smith_match', 'Matching on the Smith chart'),
}
GENERAL = [
    ('formula-sheet.pdf', 'Formula and constants sheet (PDF)'),
    ('reading-guide.pdf', 'Reading, standards and laboratory guide (PDF)'),
    ('smith-chart-blank.pdf', 'Blank Smith chart to print (PDF)'),
]
NEW_WINDOW, EMBED = 3, 1    # RESOURCELIB_DISPLAY_NEW and _EMBED in Moodle
missing = []


@dataclass
class Item:
    """One "File" resource: a page made of many files with a main file, or one PDF."""
    name: str
    files: dict                 # path inside the resource -> pathlib.Path or bytes
    main: str
    intro: str = ''
    visible: bool = True

    @property
    def is_page(self):
        return self.main.endswith('.html')


@dataclass
class Section:
    number: int
    key: str
    title: str
    summary: str
    items: list = field(default_factory=list)


def need(path, what):
    """The path if it exists; otherwise note that it is missing."""
    if path.exists(): return path
    missing.append(f'{what}: {path.relative_to(REPO)}')


def tree(folder, skip=()):
    return {p.relative_to(folder).as_posix(): p for p in sorted(folder.rglob('*')) if p.is_file() and p.name not in skip}


def captions():
    spec = importlib.util.spec_from_file_location('captions', SLIDES / 'scripts' / 'extract-captions.py')
    module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    return module


def videos_item(label, spec, cap, transcripts):
    folder, first, last = spec
    number = lambda stem: int(re.match(r'[A-Z]\d-(\d+)', stem)[1])
    chosen = [v for v in transcripts[folder] if first <= number(v[0]) <= last]
    files = {}
    for stem, *_ in chosen:
        for sub, ext in (('', 'mp4'), ('posters/', 'jpg'), ('captions/', 'vtt')):
            rel = f'videos/{folder}/{sub}{stem}.{ext}'
            if need(PUBLIC / rel, 'video'): files[rel] = PUBLIC / rel
    n = len(chosen)
    intro = 'One video, about 30 seconds and without sound, with its transcript.' if n == 1 else \
        f'{n} videos, about 30 seconds each and without sound. Each video has its transcript.'
    files['index.html'] = cap.page({folder: chosen}, f'ENG3023 {label}: videos and transcripts', intro, 'videos').encode()
    return Item(f'{label} videos with transcripts', files, 'index.html')


def notebook_item(label, name, title):
    src = PUBLIC / 'notebooks'
    if not need(src / f'{name}.html', 'notebook'): return None
    files = {'index.html': src / f'{name}.html', **{f'assets/{r}': p for r, p in tree(src / 'assets').items()}}
    frames = src / 'public' / name.split('_')[0]
    if frames.is_dir(): files |= {f'public/{frames.name}/{r}': p for r, p in tree(frames).items()}
    return Item(f'{label} live notebook: {title}', files, 'index.html')


def pdf_item(name, path, download, visible=True):
    return Item(name, {download: path}, download, visible=visible) if need(path, 'PDF') else None


def session(number, deck, cap, transcripts, reuse=False):
    head = (SLIDES / f'{deck}.md').read_text('utf8').split('\n---', 1)[0]
    title = re.search(r'''^title: (['"])(.*)\1$''', head, re.M)[2].split(', ', 1)[1]       # "Lecture 6: Reflection and shielding"
    label = title.split(':')[0]
    row = re.search(rf'href="\./{deck}/".*?item-desc">(.*?)</p>', (SLIDES / 'site/index.html').read_text('utf8'), re.S)
    sec = Section(number, deck, title, html.unescape(row[1]))
    file = f'ENG3023-{label.replace(" ", "-")}'

    built = SLIDES / 'dist' / f'moodle-{deck}'
    if not (reuse and (built / 'index.html').exists()):
        subprocess.run([sys.executable, 'scripts/build-moodle.py', deck], cwd=SLIDES, check=True)
    slides = {r: p for r, p in tree(built, skip=('imsmanifest.xml', f'{deck}.pdf')).items() if not r.startswith('videos/external/')}   # third-party clips
    # A lecture has a handout for before the answers and one with them; the tutorial handouts are worked solutions.
    if deck.startswith('lecture'):
        handouts = [pdf_item(f'{label} handout (PDF)', HANDOUTS / f'{deck}-questions.pdf', f'{file}-handout.pdf'),
                    pdf_item(f'{label} handout with answers (PDF)', HANDOUTS / f'{deck}.pdf', f'{file}-handout-with-answers.pdf', visible=False)]
    elif (HANDOUTS / f'{deck}.tex').exists():
        handouts = [pdf_item(f'{label} worked solutions (PDF)', HANDOUTS / f'{deck}.pdf', f'{file}-worked-solutions.pdf', visible=False)]
    else:
        handouts = []
    sec.items = [
        Item(f'{label} slides', slides, 'index.html', 'The slides open in a new tab. Use the arrow keys to move, and press o to see all slides.'),
        pdf_item(f'{label} slides (PDF)', SLIDES / f'{deck}.pdf', f'{file}-slides.pdf'),
        *handouts,
        videos_item(label, SESSIONS[deck], cap, transcripts) if SESSIONS[deck] else None,
        notebook_item(label, *NOTEBOOKS[deck]) if deck in NOTEBOOKS else None,
    ]
    sec.items = [i for i in sec.items if i]
    return sec


# ---- Moodle backup (.mbz) ----------------------------------------------------------------------------------------
# The format of a backup made by Moodle 4.5 without users: XML files that describe the course, and each file once
# under its SHA-1. Moodle reads an empty element for everything that this course does not use.

NULL = '$@NULL@$'
EMPTY_MODULE = {
    'calendar': '<events></events>', 'comments': '<comments></comments>',
    'competencies': '<course_module_competencies><competencies></competencies></course_module_competencies>',
    'completion': '<completions><completionviews></completionviews></completions>',
    'filters': '<filters><filter_actives></filter_actives><filter_configs></filter_configs></filters>',
    'grade_history': '<grade_history><grade_grades></grade_grades></grade_history>',
    'grades': '<activity_gradebook><grade_items></grade_items><grade_letters></grade_letters></activity_gradebook>',
    'roles': '<roles><role_overrides></role_overrides><role_assignments></role_assignments></roles>',
    'xapistate': '<states></states>',
}
EMPTY_COURSE = {
    'calendar': EMPTY_MODULE['calendar'], 'comments': EMPTY_MODULE['comments'], 'filters': EMPTY_MODULE['filters'],
    'roles': EMPTY_MODULE['roles'], 'inforef': '<inforef></inforef>', 'contentbank': '<contents></contents>',
    'competencies': '<course_competencies><competencies></competencies><user_competencies></user_competencies></course_competencies>',
    'completiondefaults': '<course_completion_defaults></course_completion_defaults>',
    'enrolments': '<enrolments><enrols></enrols></enrolments>',
}
EMPTY_ROOT = {
    'badges': '<badges></badges>', 'completion': '<course_completion></course_completion>',
    'grade_history': EMPTY_MODULE['grade_history'], 'outcomes': '<outcomes_definition></outcomes_definition>',
    'gradebook': '<gradebook><attributes></attributes><grade_categories></grade_categories><grade_items></grade_items><grade_letters></grade_letters><grade_settings></grade_settings></gradebook>',
    'groups': '<groups><groupcustomfields></groupcustomfields><groupings><groupingcustomfields></groupingcustomfields></groupings></groups>',
    'questions': '<question_categories></question_categories>', 'roles': '<roles_definition></roles_definition>',
    'scales': '<scales_definition></scales_definition>', 'users': '<users></users>',
}
OFF = ('users', 'anonymize', 'role_assignments', 'blocks', 'comments', 'badges', 'calendarevents', 'userscompletion', 'logs',
       'grade_histories', 'questionbank', 'groups', 'competencies', 'customfield', 'contentbankcontent', 'xapistate', 'legacyfiles', 'imscc11')
STORED = {'.mp4', '.webp', '.jpg', '.png', '.woff', '.woff2', '.pdf', '.zip'}     # compressed already


def xml(tag, **values):
    """<tag><a>1</a>...</tag> with escaped values; None becomes Moodle's null."""
    return f'<{tag}>' + ''.join(f'<{k}>{NULL if v is None else escape(str(v))}</{k}>' for k, v in values.items()) + f'</{tag}>'


def write_mbz(path, sections, now):
    path.parent.mkdir(parents=True, exist_ok=True)
    name, stored = path.name, set()
    course_id, course_context = 1, 1
    file_rows, activities, section_rows, settings = [], [], [], []
    with zipfile.ZipFile(path, 'w') as z:
        def put(where, body):
            z.writestr(where, f'<?xml version="1.0" encoding="UTF-8"?>\n{body}', zipfile.ZIP_DEFLATED)

        def content(data, suffix):
            sha = hashlib.sha1(data).hexdigest()
            if sha not in stored:
                stored.add(sha)
                z.writestr(f'files/{sha[:2]}/{sha}', data, zipfile.ZIP_STORED if suffix in STORED else zipfile.ZIP_DEFLATED)
            return sha

        cm = file_id = 0
        for sid, sec in enumerate(sections, 1):
            ids = []
            for item in sec.items:
                cm += 1; ids.append(cm); context = 1000 + cm; refs = []
                folders = {'/'} | {'/' + '/'.join(r.split('/')[:n]) + '/' for r in item.files for n in range(1, r.count('/') + 1)}
                entries = [(f, '.', b'', None) for f in sorted(folders)] + [
                    ('/' + r[:r.rfind('/') + 1], r.split('/')[-1], src, mimetypes.guess_type(r)[0]) for r, src in item.files.items()]
                for folder, fname, src, mime in entries:
                    file_id += 1; refs.append(file_id)
                    data = src if isinstance(src, bytes) else src.read_bytes()
                    file_rows.append(f'<file id="{file_id}">' + xml('x', contenthash=content(data, pathlib.PurePath(fname).suffix.lower()),
                        contextid=context, component='mod_resource', filearea='content', itemid=0, filepath=folder, filename=fname, userid=None,
                        filesize=len(data), mimetype=mime, status=0, timecreated=now, timemodified=now, source=None, author=None, license=None,
                        sortorder=int(folder.strip('/') + fname == item.main), repositorytype=None, repositoryid=None, reference=None)[3:-4] + '</file>')
                where = f'activities/resource_{cm}'
                put(f'{where}/module.xml', f'<module id="{cm}" version="2024100700">' + xml('x', modulename='resource', sectionid=sid,
                    sectionnumber=sec.number, idnumber='', added=now, score=0, indent=0, visible=int(item.visible), visibleoncoursepage=1,
                    visibleold=int(item.visible), groupmode=0, groupingid=0, completion=0, completiongradeitemnumber=None, completionpassgrade=0,
                    completionview=0, completionexpected=0, availability=None, showdescription=int(bool(item.intro)), downloadcontent=1,
                    lang=None)[3:-4] + '<tags></tags></module>')
                intro = f'<p>{html.escape(item.intro)}</p>' if item.intro else ''
                options = 'a:0:{}' if item.is_page else 'a:1:{s:10:"printintro";i:1;}'
                put(f'{where}/resource.xml', f'<activity id="{cm}" moduleid="{cm}" modulename="resource" contextid="{context}"><resource id="{cm}">'
                    + xml('x', name=item.name, intro=intro, introformat=1, tobemigrated=0, legacyfiles=0, legacyfileslast=None,
                          display=NEW_WINDOW if item.is_page else EMBED, displayoptions=options, filterfiles=0, revision=1, timemodified=now)[3:-4]
                    + '</resource></activity>')
                put(f'{where}/inforef.xml', '<inforef><fileref>' + ''.join(f'<file><id>{i}</id></file>' for i in refs) + '</fileref></inforef>')
                for part, body in EMPTY_MODULE.items(): put(f'{where}/{part}.xml', body)
                activities.append(xml('activity', moduleid=cm, sectionid=sid, modulename='resource', title=item.name, directory=where, insubsection=''))
                settings += [('activity', f'resource_{cm}', 'included', 1), ('activity', f'resource_{cm}', 'userinfo', 0)]
            where = f'sections/section_{sid}'
            put(f'{where}/section.xml', f'<section id="{sid}">' + xml('x', number=sec.number, name=sec.title or None,
                summary=f'<p>{html.escape(sec.summary)}</p>' if sec.summary else '', summaryformat=1, sequence=','.join(map(str, ids)), visible=1,
                availabilityjson=None, component=None, itemid=None, timemodified=now)[3:-4] + '</section>')
            put(f'{where}/inforef.xml', '<inforef></inforef>')
            section_rows.append(xml('section', sectionid=sid, title=sec.title or sec.number, directory=where, parentcmid='', modname=''))
            settings += [('section', f'section_{sid}', 'included', 1), ('section', f'section_{sid}', 'userinfo', 0)]

        put('files.xml', '<files>\n' + '\n'.join(file_rows) + '\n</files>')
        put('course/course.xml', f'<course id="{course_id}" contextid="{course_context}">' + xml('x', shortname='ENG3023', fullname='ENG3023 Electromagnetic Compatibility',
            idnumber='', summary='', summaryformat=1, format='topics', showgrades=1, newsitems=0, startdate=now, enddate=0, marker=0, maxbytes=0,
            legacyfiles=0, showreports=0, visible=0, groupmode=0, groupmodeforce=0, defaultgroupingid=0, lang='', theme='', timecreated=now,
            timemodified=now, requested=0, showactivitydates=0, showcompletionconditions=1, pdfexportfont=None, enablecompletion=0,
            completionnotify=0)[3:-4] + '<category id="1"><name>ENG3023</name><description></description></category><tags></tags><customfields></customfields>'
            '<courseformatoptions></courseformatoptions></course>')
        for part, body in EMPTY_COURSE.items(): put(f'course/{part}.xml', body)
        for part, body in EMPTY_ROOT.items(): put(f'{part}.xml', body)

        root = {'filename': name, 'activities': 1, 'files': 1, 'filters': 0, **dict.fromkeys(OFF, 0)}
        rows = ''.join(xml('setting', level='root', name=k, value=v) for k, v in root.items())
        rows += ''.join(xml('setting', level=level, **{level: key}, name=f'{key}_{what}', value=v) for level, key, what, v in settings)
        info = xml('x', name=name, moodle_version='2024100700', moodle_release='4.5 (Build: 20241007)', backup_version='2024100700', backup_release='4.5',
                   backup_date=now, mnet_remoteusers=0, include_files=1, include_file_references_to_external_content=0, original_wwwroot='https://eng3023.invalid',
                   original_site_identifier_hash=hashlib.md5(b'ENG3023').hexdigest(), original_course_id=course_id, original_course_format='topics',
                   original_course_fullname='ENG3023 Electromagnetic Compatibility', original_course_shortname='ENG3023', original_course_startdate=now,
                   original_course_enddate=0, original_course_contextid=course_context, original_system_contextid=1)[3:-4]
        detail = xml('detail', type='course', format='moodle2', interactive=1, mode=10, execution=1, executiontime=0).replace(
            '<detail>', f'<detail backup_id="{hashlib.md5(f"{name}{now}".encode()).hexdigest()}">')
        put('moodle_backup.xml', f'<moodle_backup><information>{info}<details>{detail}</details><contents>'
            f'<activities>{"".join(activities)}</activities><sections>{"".join(section_rows)}</sections>'
            + xml('course', courseid=course_id, title='ENG3023', directory='course') + f'</contents><settings>{rows}</settings></information></moodle_backup>')
    return path.stat().st_size


def write_files(folder, sec):
    """The items of a section as files: a page as a zip (upload, unzip, set index.html as the main file), a PDF as it is."""
    folder.mkdir(parents=True, exist_ok=True)
    for item in sec.items:
        if not item.is_page:
            shutil.copy(item.files[item.main], folder / item.main); continue
        kind = re.sub(r'^\w+ \d+ ', '', item.name).split(':')[0].replace(' ', '-')
        with zipfile.ZipFile(folder / f'ENG3023-{sec.title.split(":")[0].replace(" ", "-")}-{kind}.zip', 'w', zipfile.ZIP_DEFLATED) as z:
            for rel, src in item.files.items():
                z.writestr(rel, src if isinstance(src, bytes) else src.read_bytes())


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('decks', nargs='*', metavar='deck', help='sessions to build (default: all)')
    ap.add_argument('--partial', action='store_true', help='leave out parts that are not built')
    ap.add_argument('--reuse', action='store_true', help='pack the decks as they are in dist/moodle-<deck>/ instead of building them again')
    args = ap.parse_args()
    unknown = [d for d in args.decks if d not in SESSIONS]
    if unknown: ap.error(f'unknown session: {", ".join(unknown)}')

    out = SLIDES / 'dist' / 'moodle'
    now, cap = int(time.time()), captions()
    transcripts = cap.collect(write=False)
    general = Section(0, 'general', '', '', [i for i in (pdf_item(name, PUBLIC / 'handouts' / f, f'ENG3023-{f}') for f, name in GENERAL) if i])
    numbers = {d: n for n, d in enumerate(SESSIONS, 1)}
    sections = [session(numbers[d], d, cap, transcripts, args.reuse) for d in SESSIONS if not args.decks or d in args.decks]
    if missing:
        print('Not built yet:\n  ' + '\n  '.join(missing), file=sys.stderr)
        if not args.partial: sys.exit('Stopped. Build these parts (make moodle), or use --partial to leave them out.')

    for sec in ([] if args.decks else [general]) + sections:
        stem = f'{sec.number:02d}-{sec.key}'
        size = write_mbz(out / 'sessions' / f'{stem}.mbz', [sec], now)
        write_files(out / 'files' / stem, sec)
        print(f'{stem}.mbz: {len(sec.items)} items, {size / 1e6:.1f} MB')
    if not args.decks:
        size = write_mbz(out / 'ENG3023-course.mbz', [general, *sections], now)
        print(f'ENG3023-course.mbz: {len(sections)} sessions, {size / 1e6:.1f} MB')


if __name__ == '__main__':
    main()
