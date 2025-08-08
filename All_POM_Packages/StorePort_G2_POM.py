
class store_port_g2:

    def __init__(self):
        pass

    def verify_store_port_g2_heading(self, page):
        try:
            sp_text = page.get_by_text("StorePort G2").first.inner_text()
            print(f"\nstore port g2 text: {sp_text}")

            return sp_text
        except Exception as ex:
            print(f"\nverify_store_port_g2_heading: {type(ex).__name__}")
