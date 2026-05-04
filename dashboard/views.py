from django.shortcuts import render
from scraper.bestseller_scraper import get_bestseller_products
from scraper.product_scraper import extract_bsr
from estimator.bsr_to_sales import estimate_sales_from_bsr
from estimator.revenue_calc import calculate_revenue, calculate_market_size

# 🔥 New imports
from estimator.profit_calc import estimate_profit
from estimator.demand_score import calculate_demand_score


def dashboard_view(request):
    context = {}

    if request.method == "POST":
        url = request.POST.get("url")
        max_price = request.POST.get("max_price")

        print("URL received:", url)

        try:
            # 🔹 Step 1: Scrape products
            products = get_bestseller_products(url)
            print("Products scraped:", products)

            if not products:
                context["error"] = "No products found. Amazon may be blocking the request."
                return render(request, "index.html", context)

            # 🔹 Step 2: Apply price filter
            if max_price:
                max_price = float(max_price)
                products = [p for p in products if p["price"] <= max_price]

            if not products:
                context["error"] = "No products found under selected price."
                return render(request, "index.html", context)

            enriched_products = []

            # 🔹 Step 3: Process each product
            for product in products:
                try:
                    print("Processing:", product["title"])

                    bsr = extract_bsr(product["url"])
                    print("BSR:", bsr)

                    sales = estimate_sales_from_bsr(bsr)
                    revenue = calculate_revenue(product["price"], sales)

                    # 🔥 New features
                    profit_data = estimate_profit(product["price"], sales)
                    demand_score = calculate_demand_score(bsr, product["price"])

                    product.update({
                        "bsr": bsr,
                        "sales": sales,
                        "revenue": revenue,
                        "profit": profit_data["total_profit"],
                        "demand_score": demand_score
                    })

                    enriched_products.append(product)

                except Exception as e:
                    print("Error processing product:", e)

            if not enriched_products:
                context["error"] = "Failed to process product data."
                return render(request, "index.html", context)

            # 🔹 Step 4: Market size
            market_size = calculate_market_size(enriched_products)

            context = {
                "products": enriched_products,
                "market_size": market_size
            }

        except Exception as e:
            print("Main error:", e)
            context["error"] = "Something went wrong while processing the request."

    return render(request, "index.html", context)