'use strict';
const {requirements: records, domains, sources, source_details: sourceDetails, coverage, manifest_sha256: manifestDigest, institutional_release: institutionalRelease, revision, release} = SNAPSHOT;
const repo = 'https://github.com/Sathira-Institution/uagf-ckm';
const pinned = repo + '/blob/' + revision + '/ckm-' + release + '/';
const appRevision = document.querySelector('meta[name="uagf-build-revision"]')?.content || null;
const disclaimer = 'UAGF provides verification infrastructure. Verification is not compliance certification. Organizational applicability and legal compliance remain the responsibility of the user and their qualified advisors.';
const $ = id => document.getElementById(id);
const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const titleTH = {
  1:'ผู้รับผิดชอบการกำกับดูแล AI',2:'กรอบนโยบาย AI',3:'พันธสัญญาของผู้บริหารระดับสูง',
  4:'บทบาทและความรับผิดชอบด้านการกำกับดูแล AI',5:'ระบบบริหารความเสี่ยง AI',6:'การจำแนกความเสี่ยง AI',
  7:'การประเมินผลกระทบของ AI',15:'การกำกับดูแล AI ความเสี่ยงสูงโดยมนุษย์',16:'กระบวนการอนุมัติโดยมนุษย์',
  17:'กลไกการแทรกแซงโดยมนุษย์',20:'คุณภาพข้อมูลสำหรับ AI',21:'ที่มาและเส้นทางข้อมูล',
  22:'การจำแนกข้อมูลสำหรับ AI',25:'การเปิดเผยการใช้ระบบ AI',26:'การติดป้ายกำกับเนื้อหาสังเคราะห์',
  27:'การเปิดเผยเนื้อหาดีพเฟก',30:'การประเมินและลดอคติ',31:'การติดตามความเป็นธรรมระหว่างใช้งาน',
  35:'การบันทึกเหตุการณ์ของ AI',36:'การเก็บรักษาบันทึกตรวจสอบ',37:'การเรียกดูบันทึกตรวจสอบ',
  45:'ความรับผิดชอบของมนุษย์ต่อผลลัพธ์ AI',50:'ความมั่นคงปลอดภัยของ AI',51:'การทดสอบความมั่นคงปลอดภัยของ AI',
  52:'ความทนทานต่อการโจมตีและการทดสอบความมั่นคงปลอดภัยของ AI',60:'ฐานการประมวลผลข้อมูลส่วนบุคคลโดยชอบ',
  61:'สิทธิของเจ้าของข้อมูล',62:'การประเมินผลกระทบด้านการคุ้มครองข้อมูล',63:'การคุ้มครองข้อมูลอ่อนไหว',
  64:'การประเมินผลกระทบด้านความเป็นส่วนตัว',70:'การทดสอบความปลอดภัยของ AI',71:'เกณฑ์และการติดตามความปลอดภัย',
  72:'การย้อนคืนและระงับระบบ AI'
};
const icons = {
  search:'<circle cx="10" cy="10" r="7"/><path d="m15 15 6 6"/>',
  info:'<circle cx="12" cy="12" r="9"/><path d="M12 11v5m0-9v.4"/>',
  filter:'<path d="M3 7h4m4 0h10M3 17h11m4 0h3"/><circle cx="9" cy="7" r="2"/><circle cx="16" cy="17" r="2"/>',
  x:'<path d="m6 6 12 12M6 18 18 6"/>',
  link:'<path d="m10 13 4-4m-4 0 4-4a4 4 0 0 1 6 6l-4 4m-2 0-4 4a4 4 0 0 1-6-6l4-4"/>',
  save:'<path d="M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5"/>',
  map:'<circle cx="12" cy="5" r="3"/><circle cx="5" cy="18" r="3"/><circle cx="19" cy="18" r="3"/><path d="M12 8v3H5v4m7-4h7v4"/>',
  list:'<path d="M8 6h13M8 12h13M8 18h13M3 6h1m-1 6h1m-1 6h1"/>',
  human:'<circle cx="10" cy="7" r="4"/><path d="M2 21v-1a8 7 0 0 1 12-6m1 3 2 2 5-6"/>',
  graph:'<circle cx="12" cy="12" r="3"/><circle cx="5" cy="5" r="2"/><circle cx="19" cy="5" r="2"/><circle cx="5" cy="19" r="2"/><circle cx="19" cy="19" r="2"/><path d="m7 7 3 3m4 4 3 3M7 17l3-3m4-4 3-3"/>',
  doc:'<path d="M5 2h10l4 4v16H5zM9 8h3m-3 4h6m-6 4h6"/>',
  audit:'<rect x="4" y="4" width="16" height="18" rx="2"/><rect x="9" y="2" width="6" height="4" rx="1" fill="white"/><path d="m8 14 3 3 5-6"/>',
  book:'<path d="M12 6C9 4 5 4 2 5v14c3-1 7-1 10 1 3-2 7-2 10-1V5c-3-1-7-1-10 1v14"/>',
  shield:'<path d="M12 2 3 6v5c0 6 6 10 9 11 3-1 9-5 9-11V6ZM8 12l3 3 5-6"/>',
  building:'<path d="m2 8 10-6 10 6ZM5 11v7m5-7v7m4-7v7m5-7v7M2 21h20"/>',
  clock:'<circle cx="12" cy="12" r="9"/><path d="M12 6v6l4 2"/>',
  pin:'<path d="M12 2v2m0 16v2M2 12h2m16 0h2"/><circle cx="12" cy="12" r="7"/><circle cx="12" cy="12" r="2"/>',
  person:'<circle cx="12" cy="7" r="4"/><path d="M4 21a8 7 0 0 1 16 0"/>',
  globe:'<circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18"/>',
  github:'<path fill="currentColor" stroke="none" d="M12 1a11 11 0 0 0-3.5 21.4c.6.1.8-.2.8-.5v-2c-3.2.7-3.9-1.3-3.9-1.3-.5-1.3-1.3-1.7-1.3-1.7-1-.7.1-.7.1-.7 1.2.1 1.8 1.2 1.8 1.2 1 1.8 2.7 1.3 3.4 1 .1-.7.4-1.2.7-1.5-2.6-.3-5.2-1.3-5.2-5.6 0-1.3.4-2.3 1.2-3.1-.1-.3-.5-1.5.1-3.1 0 0 1-.3 3.2 1.2a11 11 0 0 1 5.8 0c2.2-1.5 3.2-1.2 3.2-1.2.6 1.6.2 2.8.1 3.1.8.8 1.2 1.8 1.2 3.1 0 4.3-2.7 5.3-5.2 5.6.4.4.7 1.1.7 2.1v2.9c0 .3.2.6.8.5A11 11 0 0 0 12 1Z"/>'
};
const icon = name => '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+icons[name]+'</svg>';
const byId = new Map(records.map(r=>[r.id,r]));
const pad = id => 'UGR-'+id.slice(4).padStart(3,'0');
const domain = r => r.edges.belongs_to.primary;
const norm = s => s.toLowerCase().replace(/ugr[\s-]*0*(\d+)/g,'ugr-$1');
let th = new URLSearchParams(location.search).get('lang')==='th', view='map', detail='overview', current, timeout;
let filters = {domain:'',source:'',priority:''};
const t = (en,thai) => th ? thai : en;
const label = r => esc(th ? titleTH[r.id.slice(4)] : r.label);
const priority = p => th ? ({critical:'วิกฤต',high:'สูง',medium:'ปานกลาง'})[p] : p[0].toUpperCase()+p.slice(1);
const ext = (url,text,ariaLabel='') => '<a target="_blank" rel="noopener noreferrer" href="'+esc(url)+'"'+(ariaLabel?' aria-label="'+esc(ariaLabel)+'"':'')+'>'+text+'</a>';
function button(action, name, text, more='') {
  return '<button type="button" data-action="'+action+'" '+more+'>'+(name?icon(name):'')+text+'</button>';
}
function toast(message) {
  $('toast').textContent=message;
  clearTimeout(timeout);
  timeout=setTimeout(()=>$('toast').textContent='',3200);
}
function options(id,name,values) {
  return '<label>'+name+'<select id="'+id+'"><option value="">'+t('All','ทั้งหมด')+'</option>'+
    Object.entries(values).map(([k,v])=>'<option value="'+esc(k)+'" '+(filters[id]===k?'selected':'')+'>'+esc(v)+'</option>').join('')+'</select></label>';
}
function setup() {
  document.documentElement.lang=th?'th':'en';
  const prev=$('search')?.value || '';
  $('nav').innerHTML=button('about','info','<span>'+t('About','เกี่ยวกับ')+'</span>','aria-label="'+t('About','เกี่ยวกับ')+'"')+
    button('source-index','book','<span>'+t('Sources','แหล่งอ้างอิง')+'</span>','aria-label="'+t('Browse sources','สำรวจแหล่งอ้างอิง')+'"')+
    ext(repo,icon('github')+'<span>GitHub</span>','GitHub')+
    button('language','globe',t('ไทย','EN'),'aria-label="'+t('ภาษาไทย','English')+'"');
  $('tools').innerHTML='<div class="row"><h2>'+t('Requirements','ข้อกำหนด')+'</h2>'+button('close','x','','class="mobile" aria-label="Close"')+'</div>'+
    '<div class="search">'+icon('search')+'<input type="search" id="search" aria-label="'+t('Search requirements','ค้นหาข้อกำหนด')+'" placeholder="'+t('Search by name or ID','ค้นชื่อหรือรหัส')+'"><kbd>/</kbd></div>'+
    '<div class="row count"><span aria-live="polite" id="counter"></span>'+button('filters','filter','<span id="filterLabel"></span>','aria-controls="filters" aria-expanded="false"')+'</div>'+
    '<div hidden id="filters">'+options('domain',t('Domain','หมวด'),domains)+options('source',t('Source','แหล่งอ้างอิง'),sources)+
    options('priority',t('Priority','ความสำคัญ'),Object.fromEntries(['critical','high','medium'].map(k=>[k,priority(k)])))+button('clear','',t('Clear all','ล้างทั้งหมด'))+'</div>';
  $('search').value=prev;
  $('search').oninput=results;
  $('search').onkeydown=e=>{if(e.key==='Enter') $('results').querySelector('a')?.click()};
  $('filters').onchange=e=>{filters[e.target.id]=e.target.value;results()};
  $('snapshot').innerHTML=icon('book')+'<span>'+t('Snapshot','ชุดข้อมูล')+' <b>'+release+'</b><br>'+coverage.activated+'/'+coverage.target_informational+' '+t('informational target','เป้าหมายเพื่อให้ข้อมูล')+'<br>'+t('Gap','ช่องว่าง')+' '+coverage.gap+' · '+t('not approval','ไม่ใช่การอนุมัติ')+'</span>';
  results();
}
function results() {
  const query=norm($('search').value.trim());
  const matches=records.filter(r=>(!filters.domain || domain(r)===filters.domain)&&
    (!filters.source || r.edges.derives_from.some(e=>e.ref===filters.source))&&
    (!filters.priority || r.priority===filters.priority)&&
    (!query || (/^(ugr-)?\d+$/.test(query)?Number(r.id.slice(4))===Number(query.replace('ugr-','')):norm([r.id,r.label,titleTH[r.id.slice(4)],r.statement,domains[domain(r)],r.expected_evidence,...r.edges.derives_from.map(e=>sources[e.ref]+' '+(e.locator||''))].join(' ')).includes(query))));
  const n=Object.values(filters).filter(Boolean).length;
  $('filterLabel').textContent=t('Filters','ตัวกรอง')+(n?' ('+n+')':'');
  $('counter').textContent=matches.length+t(' of ',' จาก ')+records.length;
  $('results').innerHTML=matches.map(r=>'<a href="#'+pad(r.id)+'" '+(r===current?'aria-current="page"':'')+'><span class="id">'+pad(r.id)+'</span><span>'+label(r)+'</span></a>').join('')||
    '<div class="empty">'+t('No matching requirements','ไม่พบข้อกำหนด')+button('clear','',t('Clear search and filters','ล้างการค้นหาและตัวกรอง'))+'</div>';
}
function reveal() {
  const row=$('results').querySelector('[aria-current]');
  if(row) row.scrollIntoView({block:'nearest'});
}
function node(r) {
  const [color,symbol]=({'DOM-HUMAN':['blue',r.id==='UGR-16'?'audit':'human'],'DOM-GOV':['purple','building'],'DOM-ACCOUNTABILITY':['gold','shield'],'DOM-RISK':['gold','pin'],'DOM-SECURITY':['purple','shield']})[domain(r)]||['mint','doc'];
  return '<a class="node '+color+'" href="#'+pad(r.id)+'"><i>'+icon(symbol)+'</i><span><b>'+pad(r.id)+'</b>'+label(r)+'</span></a>';
}
function graph() {
  const neighbors=current.edges.references.map(id=>byId.get(id));
  const list=neighbors.map(node);
  const half=Math.ceil(list.length/2);
  const side=items=>'<div class="group">'+items.join('')+'</div>';
  $('connections').innerHTML='<div class="row"><h2>'+t('Related requirements','ข้อกำหนดที่เกี่ยวข้อง')+' <small>'+list.length+'</small></h2>'+
    '<div class="toggle">'+['map','list'].map(k=>button(k,k,t(k==='map'?'Map':'List',k==='map'?'แผนผัง':'รายการ'),'aria-pressed="'+(view===k)+'"')).join('')+'</div></div>'+
    (view==='list'?'<div class="simple">'+list.join('')+'</div>':'<div id="network"><svg id="paths" aria-hidden="true"></svg>'+
    side(list.slice(0,half))+'<div id="hub">'+icon('graph')+'<strong>'+pad(current.id)+'</strong></div>'+side(list.slice(half))+'</div>');
  if($('network'))observer.observe($('network'));
}
function connect(){
  if(!$('network'))return;
  const rect=$('network').getBoundingClientRect(), center=$('hub').getBoundingClientRect();
  const x=center.left+center.width/2-rect.left, y=center.top+center.height/2-rect.top;
  if(!rect.width)return;
  $('paths').innerHTML=Array.from($('network').querySelectorAll('a')).map(a=>{
    const b=a.getBoundingClientRect();
    const tx=(b.left>center.left?b.left:b.right)-rect.left,ty=b.top+b.height/2-rect.top;
    const mid=(x+tx)/2;
    const d='M'+x+' '+y+' C'+mid+' '+y+' '+mid+' '+ty+' '+tx+' '+ty;
    return '<path d="'+d+'"/><circle cx="'+tx+'" cy="'+ty+'" r="3.6"/>';
  }).join('');
}
const observer=new ResizeObserver(connect);
const sourceKind = kind => ({
  regulation_text:t('Official regulation text','ตัวบทกฎหมายทางการ'),
  catalogue_only:t('Official catalogue; clause text not verified','ทะเบียนทางการ ยังไม่ตรวจเนื้อหาข้อ'),
  versioned_document:t('Official versioned document','เอกสารทางการระบุรุ่น'),
  current_text_edition_review:t('Current text; historical edition requires review','ตัวบทปัจจุบัน ต้องตรวจฉบับย้อนหลัง'),
  gazette_text:t('Official gazette text','ราชกิจจานุเบกษาฉบับทางการ'),
  edition_selection_pending:t('Official source; edition selection pending','แหล่งทางการ ยังไม่ยืนยันฉบับ')
})[kind] || kind;
const edition = v => !v || v==='unversioned' ? t('Edition unresolved','ยังไม่ระบุฉบับ') : esc(v);
function sourceLinks(id){
  const a=sourceDetails[id], n=a.official_navigation;
  return '<p>'+t('CKM instrument edition','ฉบับเอกสารใน CKM')+': '+edition(a.instrument_version)+' · '+t('Jurisdiction (CKM)','เขตอำนาจตาม CKM')+': '+esc(a.jurisdiction)+'</p>'+
    '<p>'+ext(pinned+'references/'+id+'.yaml',t('CKM source record','ระเบียนแหล่งที่มาใน CKM'))+' · '+ext(n.url,t('Official source','แหล่งทางการ'))+'</p>'+
    '<p class="muted">'+esc(sourceKind(n.kind))+' · '+t('Navigation checked','ตรวจลิงก์นำทาง')+' '+esc(n.checked_on)+' · '+t('Not mapping verification','ไม่ใช่การยืนยันการเชื่อมโยง')+'</p>'+
    '<p class="muted">'+t('Source record lifecycle','สถานะระเบียนแหล่งอ้างอิง')+': '+esc(a.status)+' · '+t('Source verification','การยืนยันแหล่งอ้างอิง')+': '+esc(a.verification)+'</p>'+
    '<p class="muted">'+t('CKM provenance','ที่มาระเบียน CKM')+': '+esc(a.provenance.batch)+' · '+esc(a.provenance.minted_by)+' · '+esc(a.provenance.note)+'</p>';
}
function sourceIndex(id){
  const links = Object.keys(sources).map(key => {
    const hits=records.filter(r=>r.edges.derives_from.some(e=>e.ref===key));
    return button('source-index:'+key,'book',esc(sources[key])+' · '+hits.length);
  }).join('');
  const matches = id ? records.filter(r=>r.edges.derives_from.some(e=>e.ref===id)) : [];
  const rows = matches.map(r=>{
    const edges=r.edges.derives_from.filter(e=>e.ref===id);
    return '<li><a href="#'+pad(r.id)+'">'+pad(r.id)+' · '+label(r)+'</a><ul>'+edges.map(e=>'<li>'+t('Derives from (pending)','อ้างอิงจาก (รอตรวจสอบ)')+' · '+edition(e.version)+' · '+esc(e.locator||t('Locator missing','ยังไม่ระบุตำแหน่ง'))+'</li>').join('')+'</ul></li>';
  }).join('');
  const body='<p>'+t('Reverse index of recorded derives_from edges, not equivalence or compliance. All mappings remain pending.','ดัชนีย้อนกลับจากความสัมพันธ์ derives_from ในระเบียน ไม่ใช่ความเทียบเท่าหรือการรับรอง ทุก mapping ยังรอตรวจสอบ')+'</p><div class="source-index-buttons">'+links+'</div>'+
    (id?'<h3>'+esc(sources[id])+'</h3>'+sourceLinks(id)+'<p>'+matches.length+' '+t('linked requirements','ข้อกำหนดที่เชื่อมโยง')+'</p><ul class="source-index-list">'+rows+'</ul>':'<p>'+t('Select a source to browse its linked requirements.','เลือกแหล่งอ้างอิงเพื่อสำรวจข้อกำหนดที่เกี่ยวข้อง')+'</p>');
  if($('dialog').open){$('dialog').close();}
  modal(t('Source → requirement','แหล่งอ้างอิง → ข้อกำหนด'),body);
}
const walkthroughs={
  'UGR-15':{
    weak:['A policy says humans oversee AI, without named authority, review records or a tested intervention.','มีนโยบายกำกับดูแล แต่ไม่ระบุผู้มีอำนาจ ไม่มีบันทึกการทบทวนหรือทดสอบการแทรกแซง'],
    strong:['A documented responsibility and approval workflow, plus timestamped review and override records, with tests showing a human could act before the consequence.','ระบุผู้รับผิดชอบและขั้นตอนอนุมัติ มีบันทึกทบทวนและ override พร้อมผลทดสอบว่ามนุษย์ดำเนินการทันก่อนเกิดผลกระทบ']},
  'UGR-17':{
    weak:['A stop button or automated blocking log alone, without proof an authorized operator can intervene.','มีปุ่มหยุดหรือ log การบล็อกอัตโนมัติ โดยไม่มีหลักฐานว่าผู้ควบคุมที่ได้รับอนุญาตแทรกแซงได้'],
    strong:['A representative intervention test recording the authorized operator, trigger, intervention time, observed response and independent check of the achieved state.','ผลทดสอบการแทรกแซงในกรณีตัวแทน โดยบันทึกผู้มีอำนาจ ตัวกระตุ้น เวลา การตอบสนองที่สังเกต และผลตรวจสถานะปลายทาง']},
  'UGR-71':{
    weak:['A threshold document without monitored traces, alert timing or follow-up records.','มีเอกสารเกณฑ์ แต่ไม่มีข้อมูลติดตาม เวลาการแจ้งเตือน หรือบันทึกตอบสนอง'],
    strong:['Versioned safety thresholds, timestamped monitoring traces and a threshold-breach test showing an alert and recorded incident response.','เกณฑ์ความปลอดภัยระบุรุ่น ข้อมูลติดตามมีเวลา และการทดสอบเมื่อเกินเกณฑ์ที่แสดงการแจ้งเตือนกับบันทึกการตอบสนอง']},
};
function evidenceWalkthrough(r){
  const w=walkthroughs[r.id];
  return !w?'':'<section class="walkthrough"><h3>'+t('Illustrative evidence walkthrough','ตัวอย่างพิจารณาหลักฐาน')+'</h3><p>'+t('Editorial examples only; not ratified controls, not an assessment or proof of compliance.','ตัวอย่างประกอบการอ่านเท่านั้น ไม่ใช่มาตรการที่รับรองแล้ว ไม่ใช่ผลประเมินหรือหลักฐานการปฏิบัติตามกฎหมาย')+'</p><h4>'+t('Insufficient by itself','ไม่เพียงพอเมื่อใช้ลำพัง')+'</h4><p>'+esc(t(...w.weak))+'</p><h4>'+t('Stronger candidate evidence','ตัวอย่างหลักฐานที่มีน้ำหนักกว่า')+'</h4><p>'+esc(t(...w.strong))+'</p></section>';
}
function details(){
  const r=current,src=r.edges.derives_from;
  const tabs={overview:t('Overview','ภาพรวม'),evidence:t('Evidence & controls','หลักฐานและมาตรการ'),sources:t('Sources','แหล่งอ้างอิง')+' ('+src.length+')'};
  const section=(i,title,body)=>'<section><h3>'+icon(i)+title+'</h3>'+body+'</section>';
  const para=text=>'<p lang="en">'+esc(text)+'</p>';
  let body='';
  if(detail==='overview'){
    body=section('pin',t('Intent','เจตนา'),para(r.intent))+section('person',t('Applies to','ขอบเขต'),para(r.applicability))+
      section('clock',t('Lifecycle stages','ช่วงการใช้งาน'),para(r.lifecycle_stages.join(' · ')))+section('shield',t('Risk categories','ประเภทความเสี่ยง'),para(r.risk_categories.join(' · ')));
  }else if(detail==='evidence'){
    body=section('audit',t('Expected evidence','หลักฐานที่คาดหวัง'),para(r.expected_evidence))+
     section('shield',t('Related controls','มาตรการที่เกี่ยวข้อง'),para(r.related_controls))+
     section('doc',t('Implementation guidance','แนวทางดำเนินการ'),'<ol lang="en">'+r.implementation_guidance.map(g=>'<li>'+esc(g)+'</li>').join('')+'</ol>')+evidenceWalkthrough(r);
  }else{
    body=src.map(e=>'<div class="source"><div><h3>'+esc(sources[e.ref])+'</h3><p>'+t('Recorded derives_from','ความสัมพันธ์ derives_from')+' · '+t('Mapping edition','ฉบับที่เชื่อมโยง')+': '+edition(e.version)+' · '+esc(e.locator||t('Locator missing','ยังไม่ระบุตำแหน่ง'))+'</p>'+sourceLinks(e.ref)+button('source-index:'+e.ref,'book',t('Browse linked requirements','ดูข้อกำหนดที่เชื่อมโยง'))+'</div><span>'+t('Pending review','รอตรวจสอบ')+'</span></div>').join('');
    body+='<p>'+t('Source records describe proposed mappings. Check the original text and its scope before relying on a citation.','ควรตรวจฉบับต้นทางและขอบเขตการใช้ก่อนอ้างอิง ข้อมูลเหล่านี้ยังรอการทวนสอบ')+'</p>';
  }
  $('details').innerHTML='<div class="tabs">'+Object.entries(tabs).map(([key,text])=>button(key,'',text,'aria-pressed="'+(detail===key)+'"')).join('')+'</div><div class="'+(detail==='sources'?'sources':'facts')+'">'+body+'</div>';
}
// Editorial reading notes are kept outside the CKM and its export.
function caution(id){
  if(id==='UGR-27') return t('Check the definition cited in the second EU reference against the 2024 text before reuse.','ตรวจตำแหน่งนิยามในการอ้าง EU ลำดับที่สองกับฉบับปี 2024 ก่อนนำไปใช้');
  if(id==='UGR-36') return t('The five-year period in this record has not been verified as a legal minimum.','ยังไม่ได้ยืนยันว่าระยะเวลา 5 ปีในข้อนี้เป็นขั้นต่ำตามกฎหมาย');
  if(id==='UGR-62'||id==='UGR-64') return t('The cited Thai PDPA provision has not been verified as a basis for this assessment duty.','ยังไม่ได้ยืนยันว่ามาตราใน PDPA ไทยที่อ้างรองรับหน้าที่ประเมินนี้');
  if(id==='UGR-25'||id==='UGR-26') return t('At least one source edition is unresolved.','มีแหล่งอ้างอิงที่ยังไม่ระบุฉบับ');
  return '';
}
function draw(){
  observer.disconnect();
  const r=current;
  document.title=pad(r.id)+' · '+r.label+' | UAGF Explorer';
  $('main').innerHTML='<article><div class="row context">'+button('browse','list',t('Browse','ค้นหา'),'class="mobile"')+
   '<div class="crumb">'+icon('book')+esc(domains[domain(r)])+'</div><div class="actions">'+
   button('share','link','<span>'+t('Copy link','คัดลอกลิงก์')+'</span>','aria-label="'+t('Copy link','คัดลอกลิงก์')+'"')+
   button('export','save','<span>'+t('Export','ส่งออก')+'</span>','aria-label="Export JSON"')+'</div></div>'+
   '<div class="badges"><b>'+pad(r.id)+'</b><span class="'+r.priority+'">'+t('Priority','ความสำคัญ')+'&#58; '+priority(r.priority)+'</span></div>'+
   '<h1>'+label(r)+'</h1>'+(th?'<div class="original" lang="en">'+esc(r.label)+'</div>':'')+
   '<p class="statement" lang="en">'+esc(r.statement)+'</p>'+
   '<div class="authority"><p><b>'+t('Snapshot lifecycle','สถานะในชุดข้อมูล')+'</b>: '+esc(r.status)+' · '+esc(r.id)+' · v'+esc(r.version)+'</p><p><b>'+t('Mapping verification','การทวนสอบ mapping')+'</b>: '+t('Pending review','รอตรวจสอบ')+'</p><p><b>'+t('Institutional release authority','อำนาจเผยแพร่ระดับสถาบัน')+'</b>: '+esc(institutionalRelease)+'</p><p class="muted">'+t('Published snapshot status is not source verification or approval for a new release.','สถานะ published ใน snapshot ไม่ใช่การยืนยันแหล่งอ้างอิงหรืออนุมัติรุ่นเผยแพร่ใหม่')+'</p></div>'+
   (th&&r.id==='UGR-15'?'<p class="translation">คำอธิบายไทยประกอบการอ่าน · ผู้ดูแลต้องสามารถแทรกแซง เปลี่ยนผลการตัดสินใจ หรือหยุดระบบ AI ความเสี่ยงสูงได้เมื่อจำเป็น</p>':'')+
   (caution(r.id)?'<div class="caution">'+icon('info')+'<span>'+caution(r.id)+'</span></div>':'')+
   '<div id="connections"></div><div class="notice">'+icon('clock')+'<span>'+t('Source mappings pending review.','แหล่งอ้างอิงทั้งหมดรอตรวจสอบ')+'</span>'+button('review','',t('View sources','ดูแหล่งที่มา'))+'</div>'+
   '<div id="details"></div>'+
   '<footer><div>'+ext(pinned+'requirements/'+r.id+'.yaml',t('Original record','ระเบียนต้นฉบับ'))+' · '+ext(repo+'/tree/'+revision,revision.slice(0,7))+' · Sathira Institution · '+ext('https://creativecommons.org/licenses/by/4.0/','CC BY 4.0')+'</div>'+
   '<p>'+t('Interactive prototype','ต้นแบบเชิงโต้ตอบ · ชื่อไทยใช้ประกอบการอ่าน ข้อความต้นฉบับเป็นภาษาอังกฤษ')+' · '+release+'</p><p class="build-meta">'+t('Snapshot manifest SHA-256','SHA-256 ของ manifest')+': <code>'+esc(manifestDigest)+'</code></p><p class="build-meta">'+t('Application build revision','revision ของแอป')+': '+(appRevision?ext(repo+'/commit/'+appRevision,esc(appRevision)):t('Unpackaged; deployment revision unverified','ยังไม่ผ่านการจัดแพ็ก; ไม่ยืนยัน revision ที่ deploy'))+'</p><p lang="en">'+disclaimer+'</p></footer></article>';
  graph();details();
}
function navigate(){
  const key=location.hash.slice(1).match(/^UGR-0*(\d+)$/i);
  const next=key&&byId.get('UGR-'+key[1]);
  current=next||byId.get('UGR-15');
  if(!next&&location.hash) toast(t('Unknown ID. Showing UGR-015.','ไม่พบรหัสที่ระบุ แสดง UGR-015'));
  detail='overview';setup();draw();reveal();$('main').scrollTop=0;
  $('main').focus({preventScroll:true});
}
function drawer(open){
  document.body.classList.toggle('open',open);
  $('veil').hidden=!open;
  $('main').inert=open;
  document.querySelector('header').inert=open;
  $('library').setAttribute('aria-label',t('Requirements','ข้อกำหนด'));
  if(open){reveal();$('search').focus()}else $('main').focus({preventScroll:true});
}
function modal(title,body){
  $('dialog').innerHTML='<div class="row"><h2 id="dialog-title">'+title+'</h2>'+button('dismiss','x','','aria-label="Close"')+'</div>'+body;
  $('dialog').showModal();
}
function shareURL(){
  const url=new URL(location.href);url.search='';if(appRevision&&location.protocol!=='file:')url.searchParams.set('v',appRevision);if(th)url.searchParams.set('lang','th');url.hash=pad(current.id);return url.href;
}
async function action(key){
  if(key==='language'){
    th=!th;
    if(location.protocol!=='file:') history.replaceState(null,'',shareURL());
    setup();draw();reveal();
  }
  if(key==='browse'||key==='close') drawer(key==='browse');
  if(key==='filters'){
    $('filters').hidden=!$('filters').hidden;
    document.querySelector('[data-action="filters"]').setAttribute('aria-expanded',!$('filters').hidden);
  }
  if(key==='clear'){filters={domain:'',source:'',priority:''};$('search').value='';setup();reveal()}
  if(key==='map'||key==='list'){
    view=key;observer.disconnect();graph();
    document.querySelector('[data-action="'+key+'"]').focus({preventScroll:true});
  }
  if(['overview','evidence','sources','review'].includes(key)){
    detail=key==='review'?'sources':key;details();
    document.querySelector('[data-action="'+detail+'"]').focus({preventScroll:true});
    $('details').scrollIntoView({block:'nearest'});
  }
  if(key==='about') modal('UAGF Explorer','<h3>The Open AI Governance Knowledge Explorer</h3><p>'+t('Explore 33 requirements across 11 domains. Select a connected record to follow a reference. Links show outgoing references, not equivalence.','สำรวจข้อกำหนด 33 ข้อใน 11 หมวด กดการ์ดเพื่อดูข้อที่ระเบียนปัจจุบันอ้างถึง ความสัมพันธ์ไม่ได้แปลว่าข้อกำหนดเทียบเท่ากัน')+'</p><p>'+t('All 90 mappings to 7 sources are pending review. This read-only prototype uses the Alpha snapshot. Exports include selected fields only.','การเชื่อมโยงทั้ง 90 รายการจาก 7 แหล่งยังรอตรวจสอบ ต้นแบบนี้อ่านจากชุด Alpha และส่งออกเฉพาะฟิลด์ที่เลือก ชื่อไทยเป็นคำแปลประกอบการอ่าน')+'</p><p>'+disclaimer+'</p>'+ext(pinned+'release_manifest.json','Sathira Institution · '+release+' · '+revision.slice(0,7)));
  if(key==='source-index') sourceIndex();
  if(key.startsWith('source-index:') && sourceDetails[key.slice(13)]) sourceIndex(key.slice(13));
  if(key==='dismiss') $('dialog').close();
  if(key==='share'){
    const url=shareURL();
    try{await navigator.clipboard.writeText(url);toast(t('Link copied','คัดลอกลิงก์แล้ว'))}
    catch{modal(t('Copy link','คัดลอกลิงก์'),'<input readonly aria-label="URL" value="'+esc(url)+'">');$('dialog').querySelector('input').select()}
  }
  if(key==='export'){
    const data={view:'UAGF Explorer · selected Alpha fields',release,revision,disclaimer,license:'CC BY 4.0',attribution:'Sathira Institution',source:pinned+'requirements/'+current.id+'.yaml',domain:domains[domain(current)],manifest_sha256:manifestDigest,application_build_revision:appRevision,institutional_release:institutionalRelease,coverage,source_details:Object.fromEntries(current.edges.derives_from.map(e=>[e.ref, sourceDetails[e.ref]])),requirement:current};
    const file=new Blob([JSON.stringify(data,null,2)+'\n'],{type:'application/json'});
    const a=document.createElement('a');a.href=URL.createObjectURL(file);a.download=pad(current.id)+'-alpha.json';
    a.click();setTimeout(()=>URL.revokeObjectURL(a.href),2000);
  }
}
document.addEventListener('click',e=>{
  const btn=e.target.closest('[data-action]');
  if(btn)action(btn.dataset.action);
  if(e.target.closest('a[href^="#"]')||e.target===$('veil')){
    if($('dialog').open) $('dialog').close();
    drawer(false);
  }
});
document.addEventListener('keydown',e=>{
  if($('dialog').open)return;
  if(e.key==='Escape'&&!$('veil').hidden)drawer(false);
  if(e.key==='/'&&!e.ctrlKey&&!e.metaKey&&!e.altKey&&e.target.tagName!=='INPUT'){
    e.preventDefault();if(mobile.matches)drawer(true);$('search').focus();
  }
});
const mobile=matchMedia('(max-width: 840px)');
mobile.addEventListener('change',()=>drawer(false));
window.addEventListener('hashchange',navigate);
navigate();
