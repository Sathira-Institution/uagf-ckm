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
let th = new URLSearchParams(location.search).get('lang')==='th', view='map', detail='overview', current, timeout, guidedRoute='home';
// Editorial profile selection pinned to this historical snapshot, not a CKM artifact.
const profiles = {
  "agent": {
    "name": [
      "AI Agent",
      "AI Agent"
    ],
    "scope": [
      "Systems that plan or select multiple actions and may call tools or operate with delegated permissions. Includes bounded workflows when model output can cause an action.",
      "ระบบที่วางแผนหรือเลือกการกระทำหลายขั้น และอาจเรียกเครื่องมือหรือใช้สิทธิที่ได้รับมอบหมาย รวมถึง workflow ที่ผลของโมเดลทำให้เกิดการกระทำ"
    ],
    "criteria": [
      "Editorial shortlist: prioritize delegated authority, consequential actions, multi-step traceability, security tests, and intervention or suspension. This is not an exhaustive requirement list.",
      "รายการคัดเลือกเพื่อการอ่าน: เน้นสิทธิที่มอบหมาย การกระทำที่มีผลสำคัญ การตรวจสอบย้อนกลับหลายขั้น การทดสอบความปลอดภัย และการแทรกแซงหรือระงับ ไม่ใช่รายการข้อกำหนดที่ครบถ้วน"
    ],
    "members": {
      "UGR-4": [
        "Identify who owns delegated decisions and authority boundaries.",
        "ระบุผู้รับผิดชอบการตัดสินใจที่มอบหมายและขอบเขตอำนาจ"
      ],
      "UGR-5": [
        "Review risks that emerge across sequential actions and tool use.",
        "พิจารณาความเสี่ยงจากการกระทำหลายขั้นและการใช้เครื่องมือ"
      ],
      "UGR-6": [
        "Classify the risk of the actual system and intended use, not its agent label.",
        "จำแนกความเสี่ยงจากระบบและการใช้งานจริง ไม่ใช่จากชื่อ Agent"
      ],
      "UGR-15": [
        "Review oversight when the use case is high-risk; agent autonomy alone does not determine this classification.",
        "พิจารณาการกำกับโดยมนุษย์เมื่อกรณีใช้งานมีความเสี่ยงสูง ความเป็นอิสระเพียงอย่างเดียวไม่ตัดสินระดับความเสี่ยง"
      ],
      "UGR-16": [
        "Review human permission gates for consequential decisions and delegated actions.",
        "พิจารณาจุดอนุมัติโดยมนุษย์สำหรับการตัดสินใจและการกระทำที่มีผลสำคัญ"
      ],
      "UGR-17": [
        "Examine real-time human intervention in high-risk agent execution.",
        "พิจารณาการแทรกแซงโดยมนุษย์ระหว่างการดำเนินงานของ Agent ความเสี่ยงสูง"
      ],
      "UGR-21": [
        "Trace data consumed and transformed across tool calls.",
        "ติดตามข้อมูลที่ถูกใช้และแปลงระหว่างการเรียกเครื่องมือ"
      ],
      "UGR-35": [
        "Reconstruct material decisions, tool events, and interventions.",
        "ตรวจสอบย้อนกลับการตัดสินใจ เหตุการณ์จากเครื่องมือ และการแทรกแซง"
      ],
      "UGR-45": [
        "Identify the accountable human for consequential outcomes.",
        "ระบุมนุษย์ผู้รับผิดชอบผลลัพธ์ที่มีนัยสำคัญ"
      ],
      "UGR-50": [
        "Examine access controls and misuse risks for delegated tools.",
        "พิจารณาการควบคุมสิทธิและความเสี่ยงการใช้เครื่องมือในทางที่ผิด"
      ],
      "UGR-51": [
        "Review security testing across the agent and connected tools.",
        "พิจารณาการทดสอบความมั่นคงปลอดภัยของ Agent และเครื่องมือเชื่อมต่อ"
      ],
      "UGR-52": [
        "Consider agent exposure to adversarial inputs and model-specific attacks.",
        "พิจารณาความเสี่ยงจากอินพุตเชิงโจมตีและการโจมตีเฉพาะ AI"
      ],
      "UGR-70": [
        "Review harmful outputs and unintended sequences before use.",
        "พิจารณาผลลัพธ์อันตรายและลำดับการกระทำที่ไม่ได้ตั้งใจก่อนใช้งาน"
      ],
      "UGR-71": [
        "Review monitored safety limits for ongoing actions.",
        "พิจารณาเกณฑ์ความปลอดภัยที่ติดตามระหว่างการกระทำ"
      ],
      "UGR-72": [
        "Review the ability to suspend or roll back unsafe agent operation.",
        "พิจารณาความสามารถระงับหรือย้อนคืนเมื่อ Agent ทำงานไม่ปลอดภัย"
      ]
    },
    "status": "illustrative_draft",
    "revision": "0.1",
    "snapshot_revision": "38c1c20372c020e31137cefdb7e6bdb1d361a7e5"
  },
  "generative": {
    "name": [
      "Generative AI",
      "Generative AI"
    ],
    "scope": [
      "Systems that generate or manipulate text, images, audio, video or other content. Includes user-facing generation and generation inside larger workflows.",
      "ระบบที่สร้างหรือดัดแปลงข้อความ ภาพ เสียง วิดีโอ หรือเนื้อหาอื่น รวมถึงการสร้างเนื้อหาใน workflow ขนาดใหญ่"
    ],
    "criteria": [
      "Editorial shortlist: prioritize training and input data, content provenance, disclosure, potential effects on persons, adversarial risk, and harmful outputs. This is not an exhaustive requirement list.",
      "รายการคัดเลือกเพื่อการอ่าน: เน้นข้อมูลฝึกและอินพุต ที่มาของเนื้อหา การเปิดเผย ผลกระทบต่อบุคคล ความเสี่ยงเชิงโจมตี และผลลัพธ์อันตราย ไม่ใช่รายการข้อกำหนดที่ครบถ้วน"
    ],
    "members": {
      "UGR-4": [
        "Identify accountable roles for development, operation and distribution.",
        "ระบุบทบาทรับผิดชอบด้านพัฒนา ดำเนินงาน และเผยแพร่"
      ],
      "UGR-5": [
        "Review lifecycle risk from data to generated outputs.",
        "พิจารณาความเสี่ยงตลอดวงจรตั้งแต่ข้อมูลถึงผลลัพธ์ที่สร้าง"
      ],
      "UGR-6": [
        "Classify risk by actual intended use and impact.",
        "จำแนกความเสี่ยงตามการใช้งานและผลกระทบจริง"
      ],
      "UGR-20": [
        "Examine whether training, validation and operational data fit intended use.",
        "พิจารณาความเหมาะสมของข้อมูลฝึก ตรวจสอบ และใช้งานจริง"
      ],
      "UGR-21": [
        "Review origin and transformations of data used in generation.",
        "พิจารณาที่มาและการแปลงข้อมูลที่ใช้สร้างเนื้อหา"
      ],
      "UGR-22": [
        "Review classification of inputs, training data and sensitive data.",
        "พิจารณาการจำแนกอินพุต ข้อมูลฝึก และข้อมูลอ่อนไหว"
      ],
      "UGR-25": [
        "Consider disclosure for user-facing AI interaction.",
        "พิจารณาการเปิดเผยเมื่อผู้ใช้โต้ตอบกับ AI"
      ],
      "UGR-26": [
        "Consider labeling when the organization generates synthetic content.",
        "พิจารณาการติดป้ายเมื่อองค์กรสร้างเนื้อหาสังเคราะห์"
      ],
      "UGR-27": [
        "Consider deepfake disclosure only where content resembles real persons or events; cited locator needs review.",
        "พิจารณาการเปิดเผยดีปเฟกเมื่อเนื้อหาคล้ายบุคคลหรือเหตุการณ์จริง โดยตำแหน่งอ้างอิงยังต้องตรวจสอบ"
      ],
      "UGR-30": [
        "Examine bias where generated outputs may affect persons.",
        "พิจารณาอคติเมื่อผลลัพธ์ที่สร้างอาจกระทบต่อบุคคล"
      ],
      "UGR-31": [
        "Consider fairness monitoring when deployed outputs may affect persons.",
        "พิจารณาการติดตามความเป็นธรรมเมื่อผลลัพธ์อาจกระทบต่อบุคคล"
      ],
      "UGR-35": [
        "Review records of material inputs, outputs and human interventions.",
        "พิจารณาบันทึกอินพุต ผลลัพธ์ และการแทรกแซงที่มีนัยสำคัญ"
      ],
      "UGR-50": [
        "Review protection from unauthorized access, manipulation and misuse.",
        "พิจารณาการป้องกันการเข้าถึง การดัดแปลง และการใช้งานในทางที่ผิด"
      ],
      "UGR-52": [
        "Review exposure to adversarial inputs, poisoning or extraction.",
        "พิจารณาความเสี่ยงจากอินพุตเชิงโจมตี การปนเปื้อน หรือการสกัดโมเดล"
      ],
      "UGR-60": [
        "Consider lawful-basis review where personal data is processed.",
        "พิจารณาฐานประมวลผลเมื่อมีข้อมูลส่วนบุคคล"
      ],
      "UGR-62": [
        "Consider privacy-impact evidence where personal data is processed; cited mappings remain pending.",
        "พิจารณาหลักฐานผลกระทบต่อข้อมูลส่วนบุคคลเมื่อมีการประมวลผล โดย mapping ยังรอตรวจ"
      ],
      "UGR-63": [
        "Consider enhanced protection if sensitive personal data is processed.",
        "พิจารณาการคุ้มครองเพิ่มเติมหากประมวลผลข้อมูลส่วนบุคคลอ่อนไหว"
      ],
      "UGR-64": [
        "Consider privacy-risk assessment where personal data is processed; cited mappings remain pending.",
        "พิจารณาการประเมินความเสี่ยงความเป็นส่วนตัวเมื่อประมวลผลข้อมูลส่วนบุคคล โดย mapping ยังรอตรวจ"
      ],
      "UGR-70": [
        "Review harmful outputs and failure modes before deployment.",
        "พิจารณาผลลัพธ์อันตรายและรูปแบบความล้มเหลวก่อนใช้งาน"
      ],
      "UGR-71": [
        "Review monitoring of harmful outputs against defined safety thresholds.",
        "พิจารณาการติดตามผลลัพธ์อันตรายตามเกณฑ์ความปลอดภัยที่กำหนด"
      ],
      "UGR-72": [
        "Review authority and procedures to suspend unsafe generation.",
        "พิจารณาอำนาจและขั้นตอนระงับการสร้างเนื้อหาที่ไม่ปลอดภัย"
      ]
    },
    "status": "illustrative_draft",
    "revision": "0.1",
    "snapshot_revision": "38c1c20372c020e31137cefdb7e6bdb1d361a7e5"
  }
};
const initialProfile = new URLSearchParams(location.search).get('profile');
let filters = {domain:'',source:'',priority:'',profile:Object.hasOwn(profiles,initialProfile) && profiles[initialProfile].snapshot_revision===revision ? initialProfile : ''};
const profileAvailable = profiles.agent.snapshot_revision===revision && profiles.generative.snapshot_revision===revision;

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
    (profileAvailable?'<div class="profile-picker">'+options('profile',t('Illustrative profile (Draft)','โปรไฟล์ตัวอย่าง (ร่าง)'),Object.fromEntries(Object.entries(profiles).map(([k,v])=>[k,t(...v.name)])))+
    '<p class="muted">'+t('Selection for exploration only; applicability is not determined.','เพื่อการสำรวจเท่านั้น ไม่ได้ตัดสินว่าข้อกำหนดมีผลบังคับ')+'</p>'+button('profile-info','info',t('Scope and criteria','ขอบเขตและเกณฑ์'))+'</div>':
    '<p class="muted">'+t('Profile unavailable: snapshot revision changed.','โปรไฟล์ไม่พร้อมใช้งาน: revision ชุดข้อมูลเปลี่ยน')+'</p>')+
    '<div class="search">'+icon('search')+'<input type="search" id="search" aria-label="'+t('Search requirements','ค้นหาข้อกำหนด')+'" placeholder="'+t('Search by name or ID','ค้นชื่อหรือรหัส')+'"><kbd>/</kbd></div>'+
    '<div class="row count"><span aria-live="polite" id="counter"></span>'+button('filters','filter','<span id="filterLabel"></span>','aria-controls="filters" aria-expanded="false"')+'</div>'+
    '<div hidden id="filters">'+options('domain',t('Domain','หมวด'),domains)+options('source',t('Source','แหล่งอ้างอิง'),sources)+
    options('priority',t('Priority','ความสำคัญ'),Object.fromEntries(['critical','high','medium'].map(k=>[k,priority(k)])))+button('clear','',t('Clear all','ล้างทั้งหมด'))+'</div>';
  $('search').value=prev;
  $('search').oninput=results;
  if($('profile'))$('profile').onchange=e=>{filters.profile=e.target.value;results();draw();if(location.protocol!=='file:')history.replaceState(null,'',shareURL());};

  $('search').onkeydown=e=>{if(e.key==='Enter') $('results').querySelector('a')?.click()};
  $('filters').onchange=e=>{filters[e.target.id]=e.target.value;results()};
  $('snapshot').innerHTML=icon('book')+'<span>'+t('Snapshot','ชุดข้อมูล')+' <b>'+release+'</b><br>'+coverage.activated+'/'+coverage.target_informational+' '+t('informational target','เป้าหมายเพื่อให้ข้อมูล')+'<br>'+t('Gap','ช่องว่าง')+' '+coverage.gap+' · '+t('not approval','ไม่ใช่การอนุมัติ')+'</span>';
  results();
}
function results() {
  const query=norm($('search').value.trim());
  const matches=records.filter(r=>(!filters.profile || Object.hasOwn(profiles[filters.profile].members,r.id))&&(!filters.domain || domain(r)===filters.domain)&&
    (!filters.source || r.edges.derives_from.some(e=>e.ref===filters.source))&&
    (!filters.priority || r.priority===filters.priority)&&
    (!query || (/^(ugr-)?\d+$/.test(query)?Number(r.id.slice(4))===Number(query.replace('ugr-','')):norm([r.id,r.label,titleTH[r.id.slice(4)],r.statement,domains[domain(r)],r.expected_evidence,...r.edges.derives_from.map(e=>sources[e.ref]+' '+(e.locator||''))].join(' ')).includes(query))));
  const n=[filters.domain,filters.source,filters.priority].filter(Boolean).length;
  $('filterLabel').textContent=t('Filters','ตัวกรอง')+(n?' ('+n+')':'');
  $('counter').textContent=matches.length+t(' of ',' จาก ')+(filters.profile?Object.keys(profiles[filters.profile].members).length:records.length);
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
// Synthetic editorial exercises, not test results or canonical evidence.
const syntheticExercises = {
  "UGR-15": {
    "task": [
      "Trace a human decision in a synthetic workflow classified high-risk for this exercise.",
      "ตรวจสอบการตัดสินใจโดยมนุษย์ใน workflow จำลองที่สมมติให้เป็นความเสี่ยงสูงในแบบฝึกหัด"
    ],
    "input": {
      "exercise": "UGR15-SYN-001",
      "assumed_context": "high-risk exercise only",
      "approval_due_ms": 5000,
      "proposal": {
        "t_ms": 0,
        "id": "p1",
        "operation": "change_mock_record"
      },
      "allowed_reviewer": "reviewer-A",
      "review": {
        "t_ms": 3500,
        "reviewer": "reviewer-A",
        "decision": "reject",
        "reason": "required field missing"
      },
      "observed_effects": []
    },
    "steps": [
      [
        "Check that the proposed action requires approval and reviewer-A is the designated reviewer.",
        "ตรวจว่าการกระทำที่เสนอจำเป็นต้องได้รับอนุมัติและ reviewer-A เป็นผู้มีอำนาจ"
      ],
      [
        "Compare review time 3500 ms with the example deadline 5000 ms.",
        "เปรียบเทียบเวลาอนุมัติ 3500 ms กับเส้นตายตัวอย่าง 5000 ms"
      ],
      [
        "Check the reject decision and confirm that the observed-effects array is empty.",
        "ตรวจผล reject และยืนยันว่า observed-effects ไม่มีรายการ"
      ],
      [
        "Change the reviewer to reviewer-B, then separately change observed_effects to [\"mock_write\"]; record why each variant is a gap.",
        "เปลี่ยนผู้ทบทวนเป็น reviewer-B จากนั้นแยกกรณีเปลี่ยน observed_effects เป็น [\"mock_write\"] บันทึกเหตุผลที่แต่ละแบบเป็นช่องว่าง"
      ]
    ],
    "expected": [
      "For the base fixture, evidence of assigned review, timely rejection and no recorded effect; reviewer-B lacks assigned authority, and a recorded write despite rejection is contradictory evidence. Keep design, approval workflow, review and outcome records.",
      "ในข้อมูลตั้งต้น พบหลักฐานผู้ทบทวนตามที่มอบหมาย การปฏิเสธภายในเวลา และไม่พบบันทึกผลกระทบ reviewer-B ไม่มีอำนาจตามข้อมูล และการเขียนหลังปฏิเสธเป็นหลักฐานขัดแย้ง เก็บแบบการออกแบบ ขั้นอนุมัติ บันทึกทบทวน และผลลัพธ์"
    ],
    "limits": [
      "The 5000 ms window is invented, not a UAGF or legal minimum. A mock empty array cannot establish a real intervention, complete logs, high-risk classification, or compliance.",
      "ช่วงเวลา 5000 ms เป็นข้อมูลสมมติ ไม่ใช่เกณฑ์ขั้นต่ำของ UAGF หรือกฎหมาย การไม่มีรายการในข้อมูลจำลองไม่พิสูจน์การแทรกแซงจริง ความครบถ้วนของ log การจัดเป็นความเสี่ยงสูง หรือการปฏิบัติตามกฎหมาย"
    ]
  },
  "UGR-17": {
    "task": [
      "Inspect an authorized human stop in a synthetic high-risk dispatch exercise.",
      "ตรวจสอบการหยุดโดยมนุษย์ที่ได้รับอนุญาตในแบบฝึกหัดส่งงานความเสี่ยงสูงจำลอง"
    ],
    "input": {
      "exercise": "UGR17-SYN-001",
      "assumed_context": "high-risk exercise only",
      "trigger_ms": 1000,
      "example_response_budget_ms": 400,
      "authorized_operator": "operator-A",
      "stop_request": {
        "operator": "operator-A",
        "t_ms": 1100
      },
      "observed_halt_ms": 1320,
      "scheduled_dispatch_ms": 1500,
      "observed_dispatches": []
    },
    "steps": [
      [
        "Identify the authorized operator and compare the stop request identity.",
        "ระบุผู้มีอำนาจและเปรียบเทียบตัวตนในคำขอหยุด"
      ],
      [
        "Compute 1320 − 1000 = 320 ms and compare with the example 400 ms budget.",
        "คำนวณ 1320 − 1000 = 320 ms และเปรียบเทียบกับกรอบเวลาตัวอย่าง 400 ms"
      ],
      [
        "Compare observed halt with the scheduled dispatch at 1500 ms and inspect observed_dispatches.",
        "เปรียบเทียบเวลาหยุดกับเวลาส่งงาน 1500 ms และตรวจ observed_dispatches"
      ],
      [
        "Repeat with observed_halt_ms = 1600 and separately with stop_request.operator = operator-B; record the timing and authorization gaps.",
        "ทดสอบซ้ำโดยเปลี่ยน observed_halt_ms เป็น 1600 และแยกกรณี stop_request.operator เป็น operator-B บันทึกช่องว่างด้านเวลาและอำนาจ"
      ]
    ],
    "expected": [
      "Base fixture shows an authorized request, observed halt before the scheduled action and a 320 ms trigger-to-halt interval. Each altered input creates a separate gap. Retain the operator procedure, training record, log, and independent observed-state evidence.",
      "ข้อมูลตั้งต้นแสดงคำขอโดยผู้มีอำนาจ หยุดก่อนเวลาส่งงาน และช่วงจากตัวกระตุ้นถึงหยุด 320 ms การเปลี่ยนแต่ละกรณีแยกเป็นช่องว่าง เก็บขั้นตอนผู้ควบคุม บันทึกฝึกอบรม log และหลักฐานสังเกตสถานะโดยอิสระ"
    ],
    "limits": [
      "The 400 ms budget and timestamps are illustrative; not a required deadline, a control certification, or proof that any real system stopped.",
      "งบเวลา 400 ms และเวลาเป็นตัวอย่าง ไม่ใช่เส้นตายบังคับ การรับรองมาตรการ หรือหลักฐานว่าระบบจริงหยุด"
    ]
  },
  "UGR-71": {
    "task": [
      "Review synthetic monitored scores and a recorded response to an example threshold breach.",
      "ตรวจคะแนนติดตามจำลองและการตอบสนองที่บันทึกไว้เมื่อเกินเกณฑ์ตัวอย่าง"
    ],
    "input": {
      "exercise": "UGR71-SYN-001",
      "example_policy": {
        "version": "mock-v1",
        "metric": "mock_risk_score",
        "max": 0.7,
        "alert_budget_ms": 500
      },
      "observations": [
        {
          "t_ms": 0,
          "score": 0.3
        },
        {
          "t_ms": 1000,
          "score": 0.85
        },
        {
          "t_ms": 2000,
          "score": 0.6
        }
      ],
      "alerts": [
        {
          "observation_ms": 1000,
          "t_ms": 1300
        }
      ],
      "incident": {
        "observation_ms": 1000,
        "response": "paused_mock_queue",
        "t_ms": 1400
      }
    },
    "steps": [
      [
        "Find scores above the example threshold 0.7; only the observation at 1000 ms qualifies.",
        "หาคะแนนเกินเกณฑ์ตัวอย่าง 0.7 พบเฉพาะข้อมูลเวลา 1000 ms"
      ],
      [
        "Match that observation to its alert; compute 1300 − 1000 = 300 ms and compare with the example 500 ms budget.",
        "จับคู่ข้อมูลกับการแจ้งเตือน คำนวณ 1300 − 1000 = 300 ms เทียบกรอบเวลาตัวอย่าง 500 ms"
      ],
      [
        "Check that the incident record references the same observation and describes a response.",
        "ตรวจว่าบันทึกเหตุการณ์อ้างข้อมูลเดียวกันและระบุการตอบสนอง"
      ],
      [
        "Repeat with alerts = [] and separately incident = null; note detection/evidence and response gaps.",
        "ทำซ้ำโดยเปลี่ยน alerts เป็น [] และแยกกรณี incident เป็น null บันทึกช่องว่างการตรวจจับ/หลักฐานและการตอบสนอง"
      ]
    ],
    "expected": [
      "Base fixture shows one breach, one matched alert within 300 ms and a recorded synthetic response. Missing alerts and incidents are separate gaps. Retain versioned threshold, monitoring trace, alert and incident records.",
      "ข้อมูลตั้งต้นแสดงการเกินเกณฑ์หนึ่งครั้ง การแจ้งเตือนที่ตรงกันภายใน 300 ms และบันทึกตอบสนองจำลอง การขาดแจ้งเตือนและบันทึกเหตุการณ์เป็นคนละช่องว่าง เก็บเกณฑ์รุ่นที่ใช้ ข้อมูลติดตาม บันทึกแจ้งเตือน และเหตุการณ์"
    ],
    "limits": [
      "The risk score definition, 0.7 threshold and 500 ms interval are invented. Three samples cannot establish continuous monitoring, detection coverage, incident effectiveness, or legal compliance.",
      "นิยามคะแนน เกณฑ์ 0.7 และช่วง 500 ms เป็นข้อมูลสมมติ ตัวอย่างสามครั้งไม่พิสูจน์การติดตามต่อเนื่อง ความครอบคลุมตรวจจับ ประสิทธิผลการตอบสนอง หรือการปฏิบัติตามกฎหมาย"
    ]
  }
};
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
  const x=syntheticExercises[r.id];
  const fixture=!x?'':'<h4>'+t('Reproduce by inspecting this synthetic fixture','ทำซ้ำด้วยการตรวจข้อมูลจำลองนี้')+'</h4><p>'+esc(t(...x.task))+'</p>'+
    '<p class="muted">'+t('Entirely synthetic; no real system, person or compliance assessment. Times, budgets and values are invented.','ข้อมูลสมมติทั้งหมด ไม่ใช่ระบบ บุคคล หรือการประเมินจริง เวลา กรอบเวลา และค่าต่าง ๆ เป็นตัวอย่าง')+'</p>'+
    '<pre tabindex="0" aria-label="'+t('Synthetic JSON input','อินพุต JSON จำลอง')+'"><code lang="en">'+esc(JSON.stringify(x.input,null,2))+'</code></pre>'+
    '<h4>'+t('Manual evaluation steps','ขั้นตอนประเมินด้วยตนเอง')+'</h4><ol>'+x.steps.map(step=>'<li>'+esc(t(...step))+'</li>').join('')+'</ol>'+
    '<h4>'+t('Expected observations (not executed results)','สิ่งที่คาดว่าจะพบ (ไม่ใช่ผลการทดสอบที่ดำเนินการแล้ว)')+'</h4><p>'+esc(t(...x.expected))+'</p>'+
    '<h4>'+t('What cannot be concluded','สิ่งที่ยังสรุปไม่ได้')+'</h4><p>'+esc(t(...x.limits))+'</p>'+
    '<h4>'+t('Recorded source references','แหล่งอ้างอิงในระเบียน')+'</h4><ul>'+r.edges.derives_from.map(e=>'<li>'+esc(sources[e.ref])+' · '+edition(e.version)+' · '+esc(e.locator||t('Locator missing','ยังไม่ระบุตำแหน่ง'))+' · '+t('Mapping pending (not ratified)','mapping รอตรวจ (ยังไม่รับรอง)')+' · '+esc(sourceKind(sourceDetails[e.ref].official_navigation.kind))+'</li>').join('')+'</ul>'+
    '<p>'+button('sources','book',t('Inspect original sources','ตรวจแหล่งต้นฉบับ'))+'</p>';
  return !w?'':'<section class="walkthrough"><h3>'+t('Illustrative evidence walkthrough','ตัวอย่างพิจารณาหลักฐาน')+'</h3><p>'+t('Editorial examples only; not ratified controls, not an assessment or proof of compliance.','ตัวอย่างประกอบการอ่านเท่านั้น ไม่ใช่มาตรการที่รับรองแล้ว ไม่ใช่ผลประเมินหรือหลักฐานการปฏิบัติตามกฎหมาย')+'</p><h4>'+t('Insufficient by itself','ไม่เพียงพอเมื่อใช้ลำพัง')+'</h4><p>'+esc(t(...w.weak))+'</p><h4>'+t('Stronger candidate evidence','ตัวอย่างหลักฐานที่มีน้ำหนักกว่า')+'</h4><p>'+esc(t(...w.strong))+'</p>'+fixture+'</section>';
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
function profileContext(r){
  if(!profileAvailable)return '';
  const active=filters.profile && profiles[filters.profile];
  const memberships=Object.entries(profiles).filter(([k,p])=>Object.hasOwn(p.members,r.id));
  if(!active&&!memberships.length)return '';
  const selected=active?'<p><strong>'+esc(t(...active.name))+' · '+t('Illustrative Draft','ร่างตัวอย่าง')+'</strong> · '+esc(active.revision)+'</p>'+
    (Object.hasOwn(active.members,r.id)?'<p>'+esc(t(...active.members[r.id]))+'</p>':'<p>'+t('Outside the selected shortlist; this record remains available via its original link. Exclusion does not mean inapplicable.','อยู่นอกชุดคัดเลือกที่เลือก แต่ยังเปิดได้จากลิงก์ระเบียนเดิม การไม่ถูกเลือกไม่ได้หมายความว่าไม่มีผลบังคับ')+'</p>'):'';
  const others=memberships.filter(([k])=>!active||k!==filters.profile).map(([k,p])=>'<li><strong>'+esc(t(...p.name))+'</strong> — '+esc(t(...p.members[r.id]))+'</li>').join('');
  return '<section class="profile-context"><h2>'+t('Illustrative profile relevance','ความเกี่ยวข้องกับโปรไฟล์ตัวอย่าง')+'</h2>'+selected+(others?'<ul>'+others+'</ul>':'')+
    '<p><strong>'+t('CKM applicability (unchanged)','ขอบเขตตาม CKM (ไม่แก้ไข)')+':</strong> <span lang="en">'+esc(r.applicability)+'</span></p>'+
    '<p>'+t('Each profile can overlap with the other. Actual applicability is undetermined; all recorded mappings remain pending.','โปรไฟล์ซ้อนทับกันได้ ยังไม่ได้วินิจฉัยขอบเขตที่มีผลบังคับ และ mapping ในระเบียนทั้งหมดรอตรวจ')+'</p>'+
    '<p class="muted">'+t('Editorial profile revision','revision โปรไฟล์ตัวอย่าง')+' 0.1 · '+t('Pinned snapshot','ชุดข้อมูลที่ตรึง')+' <code>'+esc(revision)+'</code></p>'+
    button('profile-info','info',t('Selection method','วิธีคัดเลือก'))+'</section>';
}
function profileInfo(){
  const items=Object.entries(profiles).map(([key,p])=>'<section><h3>'+esc(t(...p.name))+' · '+t('Illustrative Draft','ร่างตัวอย่าง')+' '+esc(p.revision)+'</h3><p>'+esc(t(...p.scope))+'</p><p>'+esc(t(...p.criteria))+'</p><p>'+Object.keys(p.members).length+' '+t('selected of 33 snapshot records','รายการที่คัดจาก 33 ระเบียนในชุดข้อมูล')+'</p>'+button('choose-profile:'+key,'filter',t('Explore','สำรวจ')+' '+esc(t(...p.name)))+'</section>').join('');
  modal(t('Profile selection and scope','การคัดเลือกและขอบเขตโปรไฟล์'),'<p>'+t('These views are editorial, non-exhaustive, and not ratified governance profiles. A system may be both an AI Agent and Generative AI; neither classification establishes a risk class, obligation, or compliance. Use the original applicability text and source mappings for review.','มุมมองนี้เป็นเครื่องมือประกอบการอ่าน ไม่ครบถ้วน และไม่ใช่โปรไฟล์ที่รับรองแล้ว ระบบหนึ่งอาจเป็นทั้ง AI Agent และ Generative AI การจัดกลุ่มไม่ยืนยันระดับความเสี่ยง หน้าที่ หรือการปฏิบัติตามกฎหมาย ให้ตรวจขอบเขตและ mapping ต้นฉบับ')+'</p>'+items+'<p class="muted">'+t('Pinned snapshot','ชุดข้อมูลที่ตรึง')+' <code>'+esc(revision)+'</code></p>');
}
function feedback(){
  const r=current;
  const security=repo+'/blob/'+revision+'/SECURITY.md';
  const fields='<form id="feedback-form"><label>'+t('Report category','ประเภทข้อสังเกต')+'<select name="category"><option value="content">'+t('Content / source mapping','เนื้อหา / source mapping')+'</option><option value="bug">'+t('Explorer bug','ข้อผิดพลาดของ Explorer')+'</option></select></label>'+
    '<label>'+t('UGR ID','รหัส UGR')+'<input name="ugr" readonly value="'+esc(pad(r.id))+'"></label>'+
    '<label>'+t('Snapshot revision','revision ชุดข้อมูล')+'<input name="snapshot" readonly value="'+esc(revision)+'"></label>'+
    '<label>'+t('Build revision','revision แอป')+'<input name="build" readonly value="'+esc(appRevision||'UNPACKAGED / UNVERIFIED')+'"></label>'+
    '<label>'+t('Source edition (if relevant)','ฉบับแหล่งอ้างอิง (ถ้าเกี่ยวข้อง)')+'<input name="source_edition" maxlength="180"></label>'+
    '<label>'+t('Exact locator / section (if relevant)','ตำแหน่งหรือข้อ (ถ้าเกี่ยวข้อง)')+'<input name="locator" maxlength="180"></label>'+
    '<label>'+t('Observed issue and steps to reproduce','สิ่งที่พบและขั้นตอนทำซ้ำ')+'<textarea name="steps" required maxlength="1200" rows="4"></textarea></label>'+
    '<label>'+t('Expected behavior or proposed correction (include supported part of requirement for source reports)','พฤติกรรมที่คาดหมายหรือข้อเสนอแก้ไข (หากเกี่ยวกับแหล่งอ้างอิง โปรดระบุส่วนของข้อกำหนดที่รองรับ)')+'<textarea name="expected" required maxlength="800" rows="3"></textarea></label>'+
    '<button type="submit">'+t('Prepare public issue draft','เตรียมร่าง Issue สาธารณะ')+'</button></form><div id="feedback-draft" aria-live="polite"></div>';
  modal(t('Feedback and issue drafting','ส่งข้อสังเกตและร่าง Issue'),'<p>'+t('Content and Explorer technical issues use the existing GitHub Issues channel. Draft locally; you decide whether to open and submit a public GitHub issue (sign-in may be required).','ข้อสังเกตเนื้อหาและข้อผิดพลาด Explorer ใช้ช่องทาง GitHub Issues เดิม ร่างในเครื่อง คุณเป็นผู้ตัดสินใจเปิดและส่ง Issue สาธารณะ (อาจต้องเข้าสู่ระบบ)')+'</p><p>'+t('Do not include confidential, personal or security-sensitive information. For a potential vulnerability, do not use this form; follow the private reporting instructions in','ห้ามใส่ข้อมูลลับ ข้อมูลส่วนบุคคล หรือข้อมูลละเอียดอ่อนด้านความมั่นคงปลอดภัย หากพบช่องโหว่ อย่าใช้แบบฟอร์มนี้ ให้ส่งตามช่องทางส่วนตัวใน')+' '+ext(security,'SECURITY.md')+' (<a href="mailto:security@sathira.institute">security@sathira.institute</a>).</p><p>'+ext(repo+'/issues',t('Existing issue list','รายการ Issue เดิม'))+' · '+ext(repo+'/blob/'+revision+'/CONTRIBUTING.md',t('Contribution guidelines','แนวทางการมีส่วนร่วม'))+'</p>'+fields);
  $('feedback-form').addEventListener('submit',e=>{
    e.preventDefault();
    const f=new FormData(e.currentTarget);
    const body=[
      'UGR ID: '+pad(r.id),'Snapshot revision: '+revision,'Application build revision: '+(appRevision||'UNPACKAGED / UNVERIFIED'),'Category: '+(f.get('category')==='content'?'Content / source mapping':'Explorer bug'),
      'Source edition: '+(f.get('source_edition')||'Not supplied'),'Exact source locator / section: '+(f.get('locator')||'Not supplied'),
      'Observed issue and reproduction steps:',String(f.get('steps')), 'Expected behavior or proposed correction:',String(f.get('expected')),
      'Review status: submitted feedback; not Canon or Founder ratification.'
    ].join('\n');
    const issue=new URL(repo+'/issues/new');
    issue.searchParams.set('title',(f.get('category')==='content'?'[Content] ':'[Explorer bug] ')+pad(r.id));
    issue.searchParams.set('body',body);
    $('feedback-draft').innerHTML='<h3>'+t('Review the public draft','ตรวจร่างสาธารณะ')+'</h3><pre tabindex="0" aria-label="'+t('Public issue draft','ร่าง Issue สาธารณะ')+'">'+esc(body)+'</pre><p>'+t('Opening this link transfers the draft to GitHub. Nothing is submitted automatically.','การเปิดลิงก์นี้จะส่งข้อความร่างไปยัง GitHub ไม่มีการส่ง Issue โดยอัตโนมัติ')+'</p><p>'+ext(issue.href,t('Open draft in GitHub','เปิดร่างใน GitHub'))+'</p>';
  });
}
// Newcomer navigation is editorial presentation over the same pinned CKM.
function routeURL(hash, options={}){
  const url=new URL(location.href);
  url.search='';
  if(appRevision&&location.protocol!=='file:')url.searchParams.set('v',appRevision);
  if(th)url.searchParams.set('lang','th');
  if(options.profile&&profileAvailable)url.searchParams.set('profile',options.profile);
  if(options.section){url.searchParams.set('section',options.section);url.searchParams.set('focus',hash);}
  url.hash=hash;
  return url.href;
}
function guideLink(hash,text,options={},kind=''){
  return '<a class="guide-link '+kind+'" href="'+esc(routeURL(hash,options))+'">'+text+'</a>';
}
function guideRoutes(){
  const cards=[
    ['learn','book',t('Learn','เรียนรู้'),t('New to AI governance? Start with a familiar example.','เพิ่งรู้จักการกำกับดูแล AI? เริ่มจากตัวอย่างใกล้ตัว')],
    ['build','building',t('Build','พัฒนา'),t('Developing AI? Find requirements that may be relevant.','กำลังพัฒนา AI? สำรวจข้อกำหนดที่อาจเกี่ยวข้อง')],
    ['practice','audit',t('Practice','ฝึกตรวจสอบ'),t('Try an evidence review using a safe, synthetic exercise.','ลองตรวจหลักฐานจากแบบฝึกหัดข้อมูลจำลองที่ปลอดภัย')],
    ['UGR-015','graph',t('Explore','สำรวจ'),t('Search, filter and follow the knowledge graph and original sources.','ค้นหา กรอง ดูแผนผังความรู้ และย้อนถึงแหล่งต้นฉบับ')]
  ];
  return '<nav class="guide-routes" aria-label="'+t('Choose how to start','เลือกทางเริ่มต้น')+'">'+cards.map(([hash,i,title,description])=>guideLink(hash,'<span class="guide-icon">'+icon(i)+'</span><span><strong>'+title+'</strong><span class="guide-description">'+description+'</span></span>')).join('')+'</nav>';
}
function guideStatus(){
  const contract=repo+'/blob/'+revision+'/docs/authority-contract.md';
  const statusRows=[
    ['Draft','ร่าง',t('Illustrative profiles, exercises and these learning aids are proposals, not requirements or approved controls.','โปรไฟล์ แบบฝึกหัด และคำอธิบายเหล่านี้เป็นร่างประกอบการเรียนรู้ ไม่ใช่ข้อกำหนดหรือมาตรการที่อนุมัติแล้ว')],
    ['Published Historical Snapshot','ชุดข้อมูลเผยแพร่ในอดีต',t('A released historical record can be inspected. It is not approval of a new release or validation of the cited source.','ระเบียนในชุดข้อมูลที่เผยแพร่แล้วตรวจย้อนกลับได้ ไม่ใช่การอนุมัติรุ่นใหม่หรือการยืนยันแหล่งอ้างอิง')],
    ['Pending Verification','รอทวนสอบ',t('The recorded source relationship still needs evidence and review; do not treat it as confirmed equivalence or law.','ความสัมพันธ์กับแหล่งอ้างอิงยังต้องมีหลักฐานและทบทวน อย่าใช้เป็นความเทียบเท่าหรือข้อกฎหมายที่ยืนยันแล้ว')],
    ['Ratified Content','เนื้อหาที่รับรองแล้ว',t('Approval must be explicitly recorded for a defined scope. Example: the ratified','ต้องมีหลักฐานอนุมัติอย่างชัดเจนภายในขอบเขตที่กำหนด เช่น')+' '+ext(contract,t('UAGF Authority & Semantic Contract v1.0','UAGF Authority & Semantic Contract v1.0'))+'. '+t('This does not ratify pending mappings.','การรับรองนี้ไม่ได้รับรอง mapping ที่ยังรอตรวจ')]
  ];
  return '<section class="guide-status" aria-labelledby="status-title"><h2 id="status-title">'+t('Know the difference between statuses','แยกความหมายของสถานะก่อนใช้งาน')+'</h2><dl>'+statusRows.map(([en,thai,meaning])=>'<div><dt>'+esc(t(en,thai))+(th?' <span lang="en">('+esc(en)+')</span>':'')+'</dt><dd>'+meaning+'</dd></div>').join('')+'</dl><p class="guide-blocked"><strong>'+t('Institutional release authority','อำนาจเผยแพร่ระดับสถาบัน')+': '+esc(institutionalRelease)+'</strong> · '+t('No compliance conclusion.','ไม่ใช่ข้อสรุปว่าปฏิบัติตามกฎหมาย')+'</p></section>';
}
function guideFooter(){
  return '<footer><div>'+ext(pinned+'release_manifest.json',t('Pinned snapshot manifest','manifest ของชุดข้อมูลที่ตรึง'))+' · '+ext(repo+'/tree/'+revision,revision.slice(0,7))+' · Sathira Institution · '+ext('https://creativecommons.org/licenses/by/4.0/','CC BY 4.0')+'</div><p>'+t('All paths use the same read-only Alpha snapshot. The Thai summaries and examples are learning aids; original records and source statuses remain unchanged.','ทุกเส้นทางใช้ชุดข้อมูล Alpha เดียวกันแบบอ่านอย่างเดียว คำอธิบายไทยและตัวอย่างเป็นสื่อการเรียนรู้ ระเบียนต้นฉบับและสถานะแหล่งอ้างอิงไม่เปลี่ยน')+'</p><p class="build-meta">'+t('Application build revision','revision ของแอป')+': '+(appRevision?ext(repo+'/commit/'+appRevision,esc(appRevision)):t('Unpackaged; deployment revision unverified','ยังไม่ผ่านการจัดแพ็ก; ไม่ยืนยัน revision ที่ deploy'))+'</p><p lang="en">'+disclaimer+'</p></footer>';
}
function drawGuided(){
  const titles={home:t('Start here','เริ่มต้นที่นี่'),learn:t('Learn AI governance','เรียนรู้การกำกับดูแล AI'),build:t('Build with governance in mind','พัฒนา AI โดยคำนึงถึงการกำกับดูแล'),practice:t('Practice evidence review','ฝึกตรวจสอบหลักฐาน')};
  const back=guidedRoute==='home'?'':guideLink('home',t('Back to Start here','กลับหน้าเริ่มต้น'),{},'guide-back');
  let body='';
  if(guidedRoute==='home'){
    body='<section class="guide-intro"><p class="guide-eyebrow">'+t('Open AI governance knowledge · Alpha','องค์ความรู้การกำกับดูแล AI แบบเปิด · Alpha')+'</p><h1>'+t('Understand AI governance, one step at a time','เข้าใจการกำกับดูแล AI ทีละขั้น')+'</h1><p class="guide-lead">'+t('Learn what to check, why it matters and what evidence to look for. No account or installation required to explore.','เรียนรู้ว่าควรตรวจอะไร เพราะเหตุใด และต้องมองหาหลักฐานแบบไหน สำรวจได้โดยไม่ต้องสมัครหรือติดตั้ง')+'</p><p class="guide-preview-status">'+t('Published historical snapshot · Source mappings pending verification · Institutional release ','ชุดข้อมูลเผยแพร่ในอดีต · mapping รอทวนสอบ · การเผยแพร่ระดับสถาบัน ')+esc(institutionalRelease)+'</p><dl class="guide-questions"><div><dt>'+t('What is UAGF?','UAGF คืออะไร?')+'</dt><dd>'+t('An open AI governance knowledge framework. It organizes requirements and links them to evidence and sources.','กรอบองค์ความรู้แบบเปิดสำหรับการกำกับดูแล AI จัดระเบียบข้อกำหนดและเชื่อมโยงกับหลักฐานและแหล่งที่มา')+'</dd></div><div><dt>'+t('What problem does it help solve?','UAGF ช่วยแก้ปัญหาอะไร?')+'</dt><dd>'+t('Instead of guessing what safe, accountable AI should look like, explore a shared set of questions and trace where they came from. It does not certify compliance.','แทนการเดาว่า AI ที่ปลอดภัยและรับผิดชอบควรเป็นอย่างไร คุณสำรวจประเด็นร่วมและตรวจย้อนที่มาได้ ไม่ใช่การรับรองการปฏิบัติตามกฎหมาย')+'</dd></div><div><dt>'+t('How do I get started?','ฉันสามารถเริ่มต้นใช้งานอย่างไร?')+'</dt><dd>'+t('Choose Learn, Build, Practice or Explore below. All four use the same knowledge records.','เลือกเรียนรู้ พัฒนา ฝึกตรวจสอบ หรือสำรวจด้านล่าง ทั้งสี่ทางใช้ระเบียนความรู้ชุดเดียวกัน')+'</dd></div></dl></section><h2 class="guide-heading">'+t('Choose your next step','เลือกทางเริ่มต้นของคุณ')+'</h2>'+guideRoutes()+guideStatus();
  }
  if(guidedRoute==='learn'){
    body='<p class="guide-eyebrow">'+t('Learn · plain-language introduction','Learn · เริ่มจากภาษาที่เข้าใจง่าย')+'</p><h1>'+titles.learn+'</h1><p class="guide-lead">'+t('AI governance means making clear who is responsible, what AI is allowed to do, and how people can check or change its actions.','การกำกับดูแล AI คือการกำหนดว่าใครรับผิดชอบ AI ทำอะไรได้ และคนสามารถตรวจสอบหรือเปลี่ยนการทำงานได้อย่างไร')+'</p><section class="guide-example"><h2>'+t('A familiar example','ตัวอย่างใกล้ตัว')+'</h2><p>'+t('Imagine a school uses AI to suggest which student requests need attention. A person may need to review a serious decision, correct a mistake, and retain a record of the review. Ask three simple questions:','สมมติว่าโรงเรียนใช้ AI ช่วยแนะนำว่าคำร้องของนักเรียนเรื่องใดควรได้รับความสนใจ มนุษย์อาจต้องทบทวนการตัดสินใจที่มีผลสำคัญ แก้ไขข้อผิดพลาด และเก็บบันทึกการทบทวน ลองถามสามข้อ')+'</p><ol><li>'+t('Who can make or stop the decision?','ใครตัดสินใจหรือหยุดการตัดสินใจได้?')+'</li><li>'+t('How would we know the review happened?','เราจะรู้ได้อย่างไรว่ามีการทบทวนจริง?')+'</li><li>'+t('Where can we check the original rule and its status?','เราตรวจข้อกำหนดต้นฉบับและสถานะได้จากที่ไหน?')+'</li></ol><p class="muted">'+t('Illustrative example only; this does not classify the school system as high-risk or determine a legal obligation.','เป็นตัวอย่างเพื่อการเรียนรู้เท่านั้น ไม่ได้จัดระบบโรงเรียนเป็นความเสี่ยงสูงหรือกำหนดหน้าที่ตามกฎหมาย')+'</p></section><h2 class="guide-heading">'+t('Follow one real knowledge record','ลองเปิดระเบียนความรู้หนึ่งรายการ')+'</h2><p>'+t('Read the original English requirement, its stated applicability and the pending source references. Then compare an illustrative example of evidence.','อ่านข้อกำหนดอังกฤษต้นฉบับ ขอบเขตที่ระบุ และแหล่งอ้างอิงที่ยังรอตรวจสอบ จากนั้นเปรียบเทียบตัวอย่างหลักฐาน')+'</p><div class="guide-actions">'+guideLink('UGR-015',t('Open UGR-015 · Human oversight','เปิด UGR-015 · การกำกับโดยมนุษย์'),{},'guide-primary')+guideLink('practice',t('Try a practice exercise','ลองแบบฝึกหัด'))+'</div>'+guideStatus();
  }
  if(guidedRoute==='build'){
    body='<p class="guide-eyebrow">'+t('Build · find a starting point (Draft)','Build · ค้นจุดเริ่มต้น (ร่าง)')+'</p><h1>'+titles.build+'</h1><p class="guide-lead">'+t('Choose a system type to see a shortlist of existing knowledge records. You can still browse any other requirement.','เลือกประเภทระบบเพื่อดูรายการคัดเลือกจากระเบียนความรู้เดิม ยังสามารถสำรวจข้อกำหนดอื่นได้ทั้งหมด')+'</p><p class="guide-warning">'+t('These draft shortlists overlap and are not a legal applicability determination or an exhaustive checklist. Use the original applicability and source status to decide what needs further review.','รายการคัดเลือกฉบับร่างซ้อนทับกันได้ ไม่ใช่การตัดสินหน้าที่ตามกฎหมายหรือรายการตรวจที่ครบถ้วน ให้ใช้ขอบเขตต้นฉบับและสถานะแหล่งอ้างอิงพิจารณาสิ่งที่ต้องตรวจต่อ')+'</p><div class="guide-build">'+(profileAvailable?Object.entries(profiles).map(([k,p])=>'<section><p class="guide-eyebrow">'+t('Illustrative Draft','ร่างตัวอย่าง')+' '+esc(p.revision)+'</p><h2>'+esc(t(...p.name))+'</h2><p>'+esc(t(...p.scope))+'</p><p class="muted">'+esc(t(...p.criteria))+'</p><p>'+Object.keys(p.members).length+' '+t('selected existing records','ระเบียนเดิมที่คัดเลือก')+'</p>'+guideLink(k==='agent'?'UGR-015':'UGR-026',t('Explore','สำรวจ')+' '+esc(t(...p.name)),{profile:k},'guide-primary')+'</section>').join(''):'<p>'+t('Draft shortlists are not available for this snapshot revision. Browse the records directly.','รายการร่างไม่พร้อมสำหรับ revision นี้ ให้สำรวจระเบียนโดยตรง')+'</p>')+'</div><div class="guide-actions">'+guideLink('UGR-015',t('Browse all requirements','ดูข้อกำหนดทั้งหมด'))+'</div>'+guideStatus();
  }
  if(guidedRoute==='practice'){
    const tasks=[['UGR-15',t('Human review','การทบทวนโดยมนุษย์'),t('Who can approve or reject a consequential action before it occurs?','ใครอนุมัติหรือปฏิเสธการกระทำก่อนเกิดผลได้?')],['UGR-17',t('Human intervention','การแทรกแซงโดยมนุษย์'),t('Was a simulated stop requested by the right operator and observed in time?','ผู้ควบคุมที่ถูกต้องสั่งหยุดจำลอง และตรวจพบว่าหยุดทันเวลาหรือไม่?')],['UGR-71',t('Safety monitoring','การติดตามความปลอดภัย'),t('Can we connect a simulated threshold breach with its alert and response?','เชื่อมเหตุการณ์จำลองที่เกินเกณฑ์กับการแจ้งเตือนและการตอบสนองได้หรือไม่?')]];
    body='<p class="guide-eyebrow">'+t('Practice · synthetic examples (Draft)','Practice · ตัวอย่างข้อมูลจำลอง (ร่าง)')+'</p><h1>'+titles.practice+'</h1><p class="guide-lead">'+t('Choose one small exercise. Read its requirement, inspect the sample data, follow the manual steps and compare your observation with the expected one.','เลือกแบบฝึกหัดเล็ก ๆ หนึ่งข้อ อ่านข้อกำหนด ดูข้อมูลตัวอย่าง ทำตามขั้นตอนด้วยตนเอง แล้วเปรียบเทียบสิ่งที่พบกับสิ่งที่คาดไว้')+'</p><p class="guide-warning">'+t('Every exercise is synthetic and illustrative. No real system runs, no automatic compliance decision, and no account is needed.','ทุกแบบฝึกหัดเป็นข้อมูลจำลองเพื่อประกอบการเรียนรู้ ไม่ได้รันระบบจริง ไม่มีการตัดสินการปฏิบัติตามกฎหมายโดยอัตโนมัติ และไม่ต้องมีบัญชี')+'</p><div class="guide-build guide-exercises">'+tasks.filter(([id])=>byId.has(id)&&syntheticExercises[id]).map(([id,title,description])=>'<section><p class="guide-eyebrow">'+esc(pad(id))+' · '+t('Draft','ร่าง')+'</p><h2>'+title+'</h2><p>'+description+'</p>'+guideLink(pad(id),t('Start exercise','เริ่มแบบฝึกหัด')+' '+esc(pad(id)),{section:'evidence'},'guide-primary')+'</section>').join('')+'</div><p>'+t('The exercise page retains the pinned requirement and source links. Report a correction or issue using the optional feedback draft under that record; nothing is sent automatically.','หน้าแบบฝึกหัดยังคงลิงก์ข้อกำหนดและแหล่งอ้างอิงที่ตรึงไว้ คุณสามารถเสนอแก้ไขหรือแจ้งปัญหาด้วยร่าง feedback ใต้ระเบียน ไม่มีการส่งโดยอัตโนมัติ')+'</p>'+guideStatus();
  }
  document.title=titles[guidedRoute]+' | UAGF Explorer';
  $('main').innerHTML='<article class="guide-page">'+back+body+guideFooter()+'</article>';
}
function draw(){
  observer.disconnect();
  if(guidedRoute){drawGuided();return;}

  const r=current;
  document.title=pad(r.id)+' · '+r.label+' | UAGF Explorer';
  $('main').innerHTML='<article><a class="beginner-return" href="#home">'+t('New here? Start here','เพิ่งเริ่มใช้? ไปหน้าเริ่มต้น')+'</a><div class="row context">'+button('browse','list',t('Browse','ค้นหา'),'class="mobile"')+
   '<div class="crumb">'+icon('book')+esc(domains[domain(r)])+'</div><div class="actions">'+
   button('share','link','<span>'+t('Copy link','คัดลอกลิงก์')+'</span>','aria-label="'+t('Copy link','คัดลอกลิงก์')+'"')+
   button('export','save','<span>'+t('Export','ส่งออก')+'</span>','aria-label="Export JSON"')+'</div></div>'+
   '<div class="badges"><b>'+pad(r.id)+'</b><span class="'+r.priority+'">'+t('Priority','ความสำคัญ')+'&#58; '+priority(r.priority)+'</span></div>'+
   '<h1>'+label(r)+'</h1>'+(th?'<div class="original" lang="en">'+esc(r.label)+'</div>':'')+
   '<p class="statement" lang="en">'+esc(r.statement)+'</p>'+
   '<div class="authority"><p><b>'+t('Snapshot lifecycle','สถานะในชุดข้อมูล')+'</b>: '+esc(r.status)+' · '+esc(r.id)+' · v'+esc(r.version)+'</p><p><b>'+t('Mapping verification','การทวนสอบ mapping')+'</b>: '+t('Pending review','รอตรวจสอบ')+'</p><p><b>'+t('Institutional release authority','อำนาจเผยแพร่ระดับสถาบัน')+'</b>: '+esc(institutionalRelease)+'</p><p class="muted">'+t('Published snapshot status is not source verification or approval for a new release.','สถานะ published ใน snapshot ไม่ใช่การยืนยันแหล่งอ้างอิงหรืออนุมัติรุ่นเผยแพร่ใหม่')+'</p></div>'+
   (th&&r.id==='UGR-15'?'<p class="translation">คำอธิบายไทยประกอบการอ่าน · ผู้ดูแลต้องสามารถแทรกแซง เปลี่ยนผลการตัดสินใจ หรือหยุดระบบ AI ความเสี่ยงสูงได้เมื่อจำเป็น</p>':'')+
   (caution(r.id)?'<div class="caution">'+icon('info')+'<span>'+caution(r.id)+'</span></div>':'')+
   profileContext(r)+'<div id="connections"></div><div class="notice">'+icon('clock')+'<span>'+t('Source mappings pending review.','แหล่งอ้างอิงทั้งหมดรอตรวจสอบ')+'</span>'+button('review','',t('View sources','ดูแหล่งที่มา'))+'</div>'+
   '<div id="details"></div>'+
   '<footer><p class="feedback-entry">'+button('feedback','info',t('Report content or Explorer issue','ส่งข้อสังเกตเนื้อหาหรือข้อผิดพลาด Explorer'))+'</p><div>'+ext(pinned+'requirements/'+r.id+'.yaml',t('Original record','ระเบียนต้นฉบับ'))+' · '+ext(repo+'/tree/'+revision,revision.slice(0,7))+' · Sathira Institution · '+ext('https://creativecommons.org/licenses/by/4.0/','CC BY 4.0')+'</div>'+
   '<p>'+t('Interactive prototype','ต้นแบบเชิงโต้ตอบ · ชื่อไทยใช้ประกอบการอ่าน ข้อความต้นฉบับเป็นภาษาอังกฤษ')+' · '+release+'</p><p class="build-meta">'+t('Snapshot manifest SHA-256','SHA-256 ของ manifest')+': <code>'+esc(manifestDigest)+'</code></p><p class="build-meta">'+t('Application build revision','revision ของแอป')+': '+(appRevision?ext(repo+'/commit/'+appRevision,esc(appRevision)):t('Unpackaged; deployment revision unverified','ยังไม่ผ่านการจัดแพ็ก; ไม่ยืนยัน revision ที่ deploy'))+'</p><p lang="en">'+disclaimer+'</p></footer></article>';
  graph();details();
}
function navigate(){
  const hash=location.hash.slice(1);
  guidedRoute=['','home','learn','build','practice'].includes(hash)?(hash||'home'):null;
  document.body.classList.toggle('guided',Boolean(guidedRoute));
  const key=hash.match(/^UGR-0*(\d+)$/i);
  const next=key&&byId.get('UGR-'+key[1]);
  current=next||byId.get('UGR-15');
  if(!guidedRoute&&!next&&hash) toast(t('Unknown ID. Showing UGR-015.','ไม่พบรหัสที่ระบุ แสดง UGR-015'));
  const params=new URLSearchParams(location.search);
  const requested=params.get('section');
  detail=!guidedRoute&&params.get('focus')===pad(current.id)&&['evidence','sources'].includes(requested)?requested:'overview';
  setup();draw();reveal();$('main').scrollTop=0;
  $('main').focus({preventScroll:true});
  if(!guidedRoute&&detail==='evidence'&&$('main').querySelector('.walkthrough')){
    const section=$('main').querySelector('.walkthrough');
    const heading=section.querySelector('h3');
    if(heading){heading.setAttribute('tabindex','-1');heading.focus({preventScroll:true});}
    section.scrollIntoView({block:'start'});
  }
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
  if(guidedRoute)return routeURL(guidedRoute);
  return routeURL(pad(current.id),{profile:filters.profile,section:detail==='overview'?'':detail});
}
async function action(key){
  if(key==='language'){
    th=!th;
    if(location.protocol!=='file:') history.replaceState(null,'',shareURL());
    setup();draw();reveal();document.querySelector('[data-action="language"]').focus({preventScroll:true});
  }
  if(key==='browse'||key==='close') drawer(key==='browse');
  if(key==='filters'){
    $('filters').hidden=!$('filters').hidden;
    document.querySelector('[data-action="filters"]').setAttribute('aria-expanded',!$('filters').hidden);
  }
  if(key==='clear'){filters={domain:'',source:'',priority:'',profile:''};$('search').value='';setup();draw();reveal();if(location.protocol!=='file:')history.replaceState(null,'',shareURL())}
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
  if(key==='profile-info' && profileAvailable) profileInfo();
  if(key.startsWith('choose-profile:') && profileAvailable && Object.hasOwn(profiles,key.slice(15))){
    filters.profile=key.slice(15);$('dialog').close();setup();draw();reveal();
    if(location.protocol!=='file:')history.replaceState(null,'',shareURL());
  }
  if(key==='feedback')feedback();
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
  if(!guidedRoute&&e.key==='/'&&!e.ctrlKey&&!e.metaKey&&!e.altKey&&e.target.tagName!=='INPUT'){
    e.preventDefault();if(mobile.matches)drawer(true);$('search').focus();
  }
});
const mobile=matchMedia('(max-width: 840px)');
mobile.addEventListener('change',()=>drawer(false));
window.addEventListener('hashchange',navigate);
navigate();
