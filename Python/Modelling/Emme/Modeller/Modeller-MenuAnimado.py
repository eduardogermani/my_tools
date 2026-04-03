import inro.modeller as _m


class DemoTool(_m.Tool()):

    input_text = _m.Attribute(unicode)
    show_input_text = _m.Attribute(bool)
    
    def page(self):
        pb = _m.ToolPageBuilder(self)
        pb.title = "Demo"
        pb.description="Demos show / hide page automation"
        pb.branding_text = "- Emme - Demo tool"        

        pb.add_checkbox("show_input_text", title=" ",
            label="Show the text box")
            
        pb.add_text_box("input_text", size=20, multi_line=True,
            title="Enter some text here:", note="")

        pb.add_html("""
<script type="text/javascript">
    $(document).ready(function()
    {
        $("#show_input_text").bind("change", function()
        {
            var checked = $(this).prop("checked");
            $("#input_text")
                .closest("div.t_element").toggle(checked);
            
        }).trigger("change");
    });
</script>""")

        return pb.render()
        
    def run(self):
        if not self.show_input_text:
            input_text = ""
        else:
            input_text = self.input_text
        self(input_text)
        
    def __call__(self, text):
        if not text:
            _m.logbook_write("Error: no text provided")
        _m.logbook_write(text)
        