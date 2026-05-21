using System;
using System.Collections.Generic;
using System.Linq;
using System.Web;
using System.Web.Mvc;
using WebOrganicFood.Models;

namespace WebOrganicFood.Controllers
{
    public class YeuThichController : Controller
    {
        OrganicEntities db = new OrganicEntities();

        private List<int> LayDanhSachYeuThich()
        {
            List<int> lst = Session["YeuThich"] as List<int>;
            if (lst == null)
            {
                lst = new List<int>();
                Session["YeuThich"] = lst;
            }
            return lst;
        }

        public ActionResult ThemYeuThich(int masp, string strURL)
        {
            List<int> lst = LayDanhSachYeuThich();
            if (!lst.Contains(masp))
            {
                lst.Add(masp);
            }
            return Redirect(strURL);
        }

        public ActionResult XoaYeuThich(int masp)
        {
            List<int> lst = LayDanhSachYeuThich();
            if (lst.Contains(masp))
            {
                lst.Remove(masp);
            }
            return RedirectToAction("Index");
        }

        public ActionResult Index()
        {
            List<int> lst = LayDanhSachYeuThich();
            List<SanPham> model = db.SanPhams.Where(n => lst.Contains(n.MaSanPham)).ToList();
            return View(model);
        }
    }
}
