"""Small independent structural and assembly acceptance fixtures."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from assemble_liberty import assemble
from view_metadata import liberty, lef, cdl, verilog

class ViewTests(unittest.TestCase):
    def test_liberty_keeps_native_units_and_power_pin_roles(self):
        text='/* cell(fake) {} */ library (X) {time_unit : "1ps"; nom_voltage:1.20; cell ("INV") { pin(A) {direction:input;} pin(Y) {direction:output; function:"!A";} pg_pin(VDD) {pg_type:primary_power;} }}'
        result=liberty(text)
        self.assertEqual(set(result['cells']),{'INV'})
        self.assertEqual(result['native_attributes'],{'time_unit':'1ps','nom_voltage':'1.20'})
        self.assertEqual(result['cells']['INV']['VDD']['pg_type'],'primary_power')
    def test_lef_and_cdl_preserve_port_names(self):
        self.assertEqual(lef('MACRO INV\n PIN A\n END A\n PIN VDD\n END VDD\nEND INV')['cells']['INV'],['A','VDD'])
        self.assertEqual(cdl('.SUBCKT INV A Y\n+ VDD VSS PARAMS: X=1\n.ENDS')['cells']['INV'],['A','Y','VDD','VSS'])
    def test_verilog_conditional_declarations_are_observations(self):
        data=verilog('module INV (A,Y,VDD); input A; output Y; inout VDD; endmodule')
        self.assertEqual(data['cells']['INV'],['A','VDD','Y'])
    def test_quoted_comment_marker_is_not_a_comment(self):
        data=liberty('library (X) { cell(INV) {pin(Y) {function:"A/*literal*/";direction:output;}}}')
        self.assertEqual(data['cells']['INV']['Y']['direction'],'output')

class AssemblyTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)/'repo';self.root.mkdir();self.output=Path(self.temp.name)/'run'/ 'X.lib'
        self.header='pdk/family/platform_000000000001/liberty/family__tt.lib';self.fragment='pdk/family/platform_000000000001/cells/inv/inv__tt.lib'
        self.files=[]
        for path,view,text in [(self.header,'liberty','library(X) {time_unit:"1ns";}\n'),(self.fragment,'liberty_fragment','cell(INV){pin(A){direction:input;}pin(Y){direction:output;function:"!A";}}')]:
            p=self.root/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text);data=p.read_bytes();self.files.append({'library_id':'X','path':path,'view':view,'sha256':hashlib.sha256(data).hexdigest(),'size':len(data)})
        self.manifest={'files':self.files}
    def test_original_fragments_form_one_derived_library(self):
        before=[(self.root/f['path']).read_bytes() for f in self.files]
        result=assemble(self.root,self.manifest,self.header,self.output)
        self.assertEqual(result['cells'],1)
        self.assertEqual(set(liberty(self.output.read_text())['cells']),{'INV'})
        self.assertEqual(before,[(self.root/f['path']).read_bytes() for f in self.files])
    def test_modified_input_fails_before_output(self):
        (self.root/self.fragment).write_text('changed')
        with self.assertRaises(ValueError):assemble(self.root,self.manifest,self.header,self.output)
        self.assertFalse(self.output.exists())
    def test_output_inside_source_is_forbidden(self):
        with self.assertRaises(ValueError):assemble(self.root,self.manifest,self.header,self.root/'out.lib')
    def test_existing_run_result_not_overwritten(self):
        self.output.parent.mkdir();self.output.write_text('earlier result')
        with self.assertRaises(ValueError):assemble(self.root,self.manifest,self.header,self.output)
        self.assertEqual(self.output.read_text(),'earlier result')
    def test_missing_fragments_are_not_a_complete_library(self):
        with self.assertRaisesRegex(ValueError,'No matching fragments'):assemble(self.root,{'files':self.files[:1]},self.header,self.output)

if __name__=='__main__':unittest.main()
