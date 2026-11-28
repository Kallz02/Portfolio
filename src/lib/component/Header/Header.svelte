<script lang="ts">
	import ThemeToggle from './ThemeToggle.svelte';
</script>

<header
	class="xl:pl-[2.5rem] shadow-b-xl shadow relative backdrop-blur-lg bg-custom-background xl:pr-[2rem] border-gray-300 lg:border-b-[0.15rem] dark:border-b-[0.15rem] z-[200] lg:border-b-black dark:text-[#f2f2f2]"
>
	<h1 class="logo">
		<a href="/"> Akshay Kalathil </a>
	</h1>

	<ul class="hidden md:flex nav">
		<li><a href="/">Home</a></li>

		<li><a href="/#skill">Tech</a></li>
		<li><a href="/#proj">Projects</a></li>
		<li><a href="/#exp">Experience</a></li>
		<li><a href="https://blog.akshayk.dev/">Blog</a></li>
		<li><a href="/contact">Contact</a></li>
	</ul>

	<ThemeToggle />
	<div class="resume dark:border-2 dark:border-[#cad8d8]">
		<a
			href="https://drive.google.com/file/d/132yDbr5WAJNLiVacQvRx0S4rXtEm4z2Z/view?usp=share_link"
			target="_blank"
			id="resume"
		>
			Resume
		</a>
	</div>
</header>

<ul
	class="flex overflow-x-auto sticky justify-around py-1 text-lg border-black shadow-lg lg:hidden top-[4.6rem] backdrop-blur-md bg-blue-200/50 z-[50] border-t-[0.125rem] border-b-[0.125rem]"
>
	<li><a href="/#proj">Projects</a></li>
	<li><a href="/#skill">Tech</a></li>
	<li><a href="/#exp">Experience</a></li>
</ul>

<style>
	header {
		display: flex;
		padding: 0.8rem 1.5rem;

		justify-content: flex-end;
		align-items: center;
		min-height: 2.5rem;
		position: sticky;
		top: 0;
		z-index: 15;
	}

	.logo {
		font-size: 2rem;
		margin-right: auto;
		font-weight: 400;
	}

	.nav {
		display: flex;
		height: 100%;
	}

	.nav a {
		font-size: 1.5rem;
		margin-left: 1rem;
		padding: 1rem;
		font-weight: 400;
	}

	.nav li {
		transition: all 0.5s;
	}

	.nav li:hover {
		z-index: 2;

		transform: scale(1.2);
	}

	.resume {
		background-color: black;
		padding: 0.4rem 0.8rem;
		border-radius: 50px;
		margin-left: 1rem;
		transition: all 0.5s;

		box-shadow: 0.2rem 0.2rem 0 hsl(var(--shadowColor));
	}

	.resume:hover {
		z-index: 2;

		transform: scale(1.2);
	}

	#resume {
		font-size: 1.2rem;
		color: whitesmoke;
	}

	@media only screen and (max-width: 1111px) {
		header {
			padding: 1rem 1rem;
		}

		.nav {
			display: flex;
			flex-direction: column;
			position: fixed;
			top: 0;
			left: 0;
			z-index: -1;
			width: 100%;
			height: 100vh;
			font-size: 5rem;
			background-color: var(--main);
			align-items: center;
			padding-top: 2.5rem;
			gap: 0rem;
			overflow-y: scroll;

			transition: all 0.5s ease-in;
			transform: translateY(-120%);
		}

		.nav:target {
			transform: translateY(0);
		}

		.nav a {
			font-size: 2rem;
			color: var(--sec);
		}

		.nav li {
			transition: all 1s;
		}

		.nav li:hover {
			transform: scale(1.5);
		}
	}

	@media only screen and (max-width: 550px) {
		.logo {
			font-size: 1.5rem;
		}
	}

	@media only screen and (max-width: 370px) {
		.logo {
			font-size: 1.2rem;
		}
	}
</style>
