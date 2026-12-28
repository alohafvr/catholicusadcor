set -o pipefail
set -e
cd /home/claude/catholicusadcor
git checkout -q e9aa9620a -- mass/data mass/cal lectio/data; rm -rf mass/reg
export PYTHONPATH=/tmp/reg
python3 /tmp/reg/run_base.py | tail -3 | cut -c1-600
python3 /tmp/reg/run_reg.py | tail -3 | cut -c1-600
python3 /tmp/reg/run_refr.py > /tmp/reg/refr.out
python3 /tmp/reg/ajustes.py
python3 /tmp/reg/vigilia.py
