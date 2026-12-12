
# [comfyui-offline] 运行前内存预检与离线安全辅助加载
def _load_offline_mem_helper():
    import importlib.util as _iu, os as _os, sys as _sys
    _k = '_comfy_offline_mem_038915dc8f'
    _m = _sys.modules.get(_k)
    if _m is None:
        _p = _os.path.normpath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '_offline_memory.py'))
        _sp = _iu.spec_from_file_location(_k, _p)
        _m = _iu.module_from_spec(_sp)
        _sys.modules[_k] = _m
        _sp.loader.exec_module(_m)
    return _m
_om = _load_offline_mem_helper()
import os
from transformers import AutoTokenizer
from comfy.sd1_clip import SDTokenizer

class MiaoBiTokenizer(SDTokenizer):
	def __init__(self, **kwargs):
		super().__init__(**kwargs)
		tokenizer_path = os.path.join(
			os.path.dirname(os.path.realpath(__file__)),
			f"tokenizer"
		)
		# remote code ok, see `clip_tokenizer_roberta.py`, no ckpt vocab
		self.tokenizer = _om.guarded_hf_call(AutoTokenizer.from_pretrained, tokenizer_path, trust_remote_code=True)

		empty = self.tokenizer('')["input_ids"]
		if self.tokens_start:
			self.start_token = empty[0]
			self.end_token = empty[1]
		else:
			self.start_token = None
			self.end_token = empty[0]

		vocab = self.tokenizer.get_vocab()
		self.inv_vocab = {v: k for k, v in vocab.items()}