for(const button of document.querySelectorAll('[data-skill-copy]')){
  const card=button.closest('article');
  const code=card.querySelector('code');
  const status=card.querySelector('[role=status]');
  button.hidden=false;
  button.addEventListener('click',async()=>{
    try{
      await navigator.clipboard.writeText(code.textContent);
      status.textContent='指示文をコピーしました。作成画面またはチャットに貼り付けてください。';
    }catch{
      card.querySelector('details').open=true;
      const selection=window.getSelection();
      selection.selectAllChildren(code);
      status.textContent='全文を選択しました。端末のコピー操作を使ってください。';
    }
  });
}
