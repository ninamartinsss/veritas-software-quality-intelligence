export {};
type Case = {name:string; suite:string; status:string; seconds:number};
type Report = {total:number; pass_rate:number|null; threshold:number; gate:boolean; cases:Case[]};
async function load(): Promise<void> {
 const summary = document.querySelector<HTMLElement>('#summary')!;
 try {
  const response = await fetch('report.json'); if (!response.ok) throw new Error('Report unavailable');
  const report: Report = await response.json();
  summary.textContent = `${report.gate?'PASS':'FAIL'} · ${report.total} tests · ${report.pass_rate===null?'N/A':report.pass_rate.toFixed(1)+'%'} passed · threshold ${report.threshold}%`;
  summary.className=report.gate?'pass':'fail';
  const body=document.querySelector<HTMLTableSectionElement>('#cases')!;
  for(const item of report.cases){const row=body.insertRow(); for(const value of [item.suite,item.name,item.status,item.seconds.toFixed(3)]) row.insertCell().textContent=value;}
 } catch(error){summary.textContent=String(error);}
}
void load();
